#!/usr/bin/env node
// Checks library.json against the posts.md files. Run before every push:
//   node scripts/check-library.mjs
// Fails (exit 1) if a post's text differs from its posts.md code block, a listed file is
// missing, a field is malformed, a LinkedIn draft/approved post has a link anywhere but its last line,
// or a placeholder isn't marked in the notes.
// HQ, Nov 19 (first comments: only the link-test posts, HQ, Dec 24; Buffer posts them): every LinkedIn draft/approved post dated after
// the natively scheduled ones (through Nov 28) is text only, has no first comment and never mentions one; a link,
// if the post's point is one, is the body's last line before the hashtags.
// Feed safe area (HQ, Nov 16): every feed PNG still to post (an Instagram or Facebook image or carousel, draft or
// approved, dated today or later in Chicago) must have a passing record in design-system/safe-area.json with the
// file's SHA-256. templates/render_many.js writes that record only when every non-decorative element sits inside
// y 150 to 1200 of the 1080x1350 canvas. A waived file is listed with its reason but doesn't fail.
// Sizes per channel (HQ, Nov 22, after Meta Business Suite cropped the natively scheduled Instagram posts): every
// post still to post (draft or approved, dated today or later in Chicago) is checked file by file against its
// channel and format, by the size read from the file's own bytes (PNG and JPEG headers, a PDF's page boxes, an
// MP4's video track), never by its name. Any mismatch fails the run. The table is SIZE_RULES below and playbook §9b.
// The feed record must also confirm the Instagram grid's 3:4 view (key content inside x 34 to 1046: grid: true),
// and an Instagram Reel's cover needs a record in reelCovers (key content inside the center 1080x1440, y 240 to 1680).
import { execFileSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const WEEK_DIR = { '2026-w45': '2026-11/wk1' }; // week 1 kept its first folder name

const ENUMS = {
  channel: ['linkedin', 'instagram', 'facebook', 'linkedin-page'],  // linkedin-page: the Day60 LinkedIn page (HQ, Dec 11), drafts only
  status: ['posted', 'approved', 'draft', 'replaced', 'retired'],  // retired: won't run, text and pictures kept
  format: ['text', 'image', 'carousel', 'document', 'video'],
  postedVia: ['buffer', 'native', ''],
};
const KEYS = ['id', 'week', 'channel', 'topic', 'date', 'time', 'status', 'title', 'format',
  'text', 'firstComment', 'link', 'files', 'notes', 'postedVia'];
const OPTIONAL = ['guide', 'annotations', 'utm_content'];  // utm_content: HQ, Dec 4 (one slug per post)
// Guide of the week (HQ, Nov 19; playbook §5 and §7b): the guides in getday60.com/guides reading order, no comparison guides
const GUIDES = ['how-to-find-the-hiring-manager', 'how-to-message-a-hiring-manager', 'follow-up-after-no-reply',
  '500-applications-no-interviews', 'how-to-message-a-recruiter', 'linkedin-connection-note-examples',
  'hiring-manager-message-examples-by-role', 'how-to-follow-up-after-applying', 'thank-you-message-after-linkedin-connection',
  'how-to-ask-for-an-informational-interview', 'how-to-ask-for-a-referral', 'how-to-write-a-thank-you-note-after-an-interview'];

function weekDir(week) {
  if (WEEK_DIR[week]) return WEEK_DIR[week];
  const y = week.slice(0, 4), wk = `wk${week.slice(-2)}`;
  const dirs = fs.readdirSync(ROOT).filter((d) => /^\d{4}-\d{2}$/.test(d)).sort();
  // a week's folder is in its own year, or in the December before it (an ISO week 1 can start there)
  for (const d of dirs.filter((d) => d.startsWith(y) || d === `${Number(y) - 1}-12`)) {
    if (fs.existsSync(path.join(ROOT, d, wk, 'posts.md'))) return `${d}/${wk}`;
  }
  return null;
}

const cache = new Map();
function sections(file) {
  if (cache.has(file)) return cache.get(file);
  const lines = fs.readFileSync(path.join(ROOT, file), 'utf8').split('\n');
  const map = new Map();
  for (let i = 0; i < lines.length; i++) {
    if (!lines[i].startsWith('### ')) continue;
    const id = lines[i].slice(4).split(' · ')[0].replace(/\s*\(.*?\)$/, '');
    let j = i + 1;
    while (j < lines.length && !lines[j].startsWith('## ') && !lines[j].startsWith('### ')) j++;
    const sec = lines.slice(i + 1, j);
    const a = sec.findIndex((l) => l.startsWith('```'));
    let text = '';
    if (a >= 0) {
      const b = sec.findIndex((l, k) => k > a && l.startsWith('```'));
      text = b > a ? sec.slice(a + 1, b).join('\n') : null;
    }
    if (map.has(id)) map.set(id, { dup: true });
    else map.set(id, { text });
  }
  cache.set(file, map);
  return map;
}

const errors = [];
const err = (id, msg) => errors.push(`${id}: ${msg}`);

// ---- real file sizes, read from the bytes ----
function mp4Size(b) {
  const boxes = (s, e) => {
    const out = [];
    for (let i = s; i + 8 <= e;) {
      let size = b.readUInt32BE(i), hdr = 8;
      const type = b.toString('latin1', i + 4, i + 8);
      if (size === 1) { size = Number(b.readBigUInt64BE(i + 8)); hdr = 16; } else if (size === 0) size = e - i;
      if (size < hdr) break;
      out.push({ type, s: i + hdr, e: Math.min(i + size, e) });
      i += size;
    }
    return out;
  };
  for (const moov of boxes(0, b.length).filter((x) => x.type === 'moov')) {
    for (const trak of boxes(moov.s, moov.e).filter((x) => x.type === 'trak')) {
      const kids = boxes(trak.s, trak.e);
      const mdia = kids.find((x) => x.type === 'mdia');
      const hdlr = mdia && boxes(mdia.s, mdia.e).find((x) => x.type === 'hdlr');
      const tkhd = kids.find((x) => x.type === 'tkhd');
      if (!hdlr || !tkhd || b.toString('latin1', hdlr.s + 8, hdlr.s + 12) !== 'vide') continue;
      const m = tkhd.s + (b[tkhd.s] === 1 ? 36 : 24) + 16; // the matrix, after the times, ids, layer and volume
      let w = Math.round(b.readUInt32BE(m + 36) / 65536), h = Math.round(b.readUInt32BE(m + 40) / 65536);
      if (b.readInt32BE(m) === 0 && b.readInt32BE(m + 4) !== 0) [w, h] = [h, w]; // rotated 90 degrees
      return { w, h };
    }
  }
  return { w: 0, h: 0 };
}
// A file entry may carry "commit": the file lives at that pinned commit on another branch (HQ, Dec 8: QA's
// demo video on media/demo-v2, not main). Its bytes are read with git, so the checks below still run on them.
function blob(f) {
  try {
    return f.commit ? execFileSync('git', ['-C', ROOT, 'show', `${f.commit}:${f.path}`], { maxBuffer: 1 << 28 })
      : fs.readFileSync(path.join(ROOT, f.path));
  } catch { return null; }
}
const hasFile = (f) => (f.commit ? blob(f) !== null : fs.existsSync(path.join(ROOT, f.path)));
function mediaInfo(abs) { return mediaInfoBuf(fs.readFileSync(abs)); }
function mediaInfoBuf(b) {
  if (b.length > 24 && b.readUInt32BE(0) === 0x89504e47) return { kind: 'image', w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
  if (b[0] === 0xff && b[1] === 0xd8) {
    for (let i = 2; i + 9 < b.length;) {
      if (b[i] !== 0xff) { i++; continue; }
      const mk = b[i + 1];
      if (mk === 0xff || mk === 0x01 || (mk >= 0xd0 && mk <= 0xd8)) { i += mk === 0xff ? 1 : 2; continue; }
      if (mk >= 0xc0 && mk <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(mk)) return { kind: 'image', w: b.readUInt16BE(i + 7), h: b.readUInt16BE(i + 5) };
      i += 2 + b.readUInt16BE(i + 2);
    }
    return { kind: 'image', w: 0, h: 0 };
  }
  if (b.toString('latin1', 4, 8) === 'ftyp') return { kind: 'video', ...mp4Size(b) };
  if (b.toString('latin1', 0, 5) === '%PDF-') {
    const t = b.toString('latin1');
    const pages = (t.match(/\/Type\s*\/Page(?![A-Za-z])/g) || []).length;
    const boxes = [...t.matchAll(/\/MediaBox\s*\[\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*\]/g)]
      .map((m) => ({ w: +m[3] - +m[1], h: +m[4] - +m[2] }));
    return { kind: 'pdf', pages, boxes };
  }
  return { kind: 'unknown' };
}
// Per channel and format (HQ, Nov 22; playbook §9b). feed/video/cover/page: the allowed WxH of those files.
const SIZE_RULES = {
  instagram: { image: { feed: ['1080x1350'] }, carousel: { feed: ['1080x1350'] },
    video: { video: ['1080x1920'], cover: ['1080x1920'], coverRequired: true } },
  facebook: { text: {}, image: { feed: ['1080x1350'] }, carousel: { feed: ['1080x1350'] },
    video: { video: ['1080x1920'], cover: ['1080x1920'] } },
  linkedin: { text: {}, image: { feed: ['1080x1350', '1200x1200'] }, document: { pdf: true, page: ['1080x1350'] },
    video: { video: ['1080x1350', '1080x1920'] } },
  'linkedin-page': { text: {}, image: { feed: ['1080x1350', '1200x1200'] } },
};
function checkSizes(p) {
  const rule = SIZE_RULES[p.channel]?.[p.format];
  if (!rule) return [`no ${p.channel} ${p.format} posts (no size rule for it)`];
  const out = [], files = p.files ?? [];
  const info = files.map((f) => { const b = hasFile(f) ? blob(f) : null; return { path: f.path, ...(b ? mediaInfoBuf(b) : { kind: 'missing' }) }; });
  const dim = (x) => `${x.w}x${x.h}`;
  const want = (x, sizes, what) => { if (!sizes.includes(dim(x))) out.push(`${x.path} is ${dim(x)}; ${p.channel} ${what} must be ${sizes.join(' or ')}`); };
  const kind = (x, k) => { if (x.kind !== k) { out.push(`${x.path} is ${x.kind === 'unknown' ? 'not an image, video or PDF' : `a ${x.kind}`}, expected a ${k}`); return false; } return true; };
  if (p.format === 'text') {
    if (files.length) out.push(`a text post lists ${files.length} file(s); a text or link post has none`);
  } else if (p.format === 'image' || p.format === 'carousel') {
    if (p.format === 'image' && files.length !== 1) out.push(`an image post has ${files.length} files, not 1`);
    if (p.format === 'carousel' && (files.length < 2 || files.length > 10)) out.push(`a carousel has ${files.length} slides (2 to 10)`);
    for (const x of info) if (kind(x, 'image')) want(x, rule.feed, p.format === 'carousel' ? 'carousel slides' : 'images');
  } else if (p.format === 'video') {
    const [v, ...rest] = info;
    if (!v) out.push('a video post with no video');
    else if (kind(v, 'video')) want(v, rule.video, 'video');
    if (rule.coverRequired && rest.length !== 1) out.push(`a Reel lists ${rest.length} cover file(s), not 1`);
    for (const x of rest) if (kind(x, 'image')) want(x, rule.cover, 'Reel covers');
  } else if (p.format === 'document') {
    const [d, ...pages] = info;
    if (d && kind(d, 'pdf')) {
      if (!d.pages || !d.boxes.length) out.push(`${d.path}: can't read its page size`);
      for (const bx of d.boxes) if (Math.abs(bx.w / bx.h - 0.8) > 0.004) out.push(`${d.path} has a ${bx.w}x${bx.h} pt page; pages must be 1080x1350 (4:5)`);
    }
    for (const x of pages) if (kind(x, 'image')) want(x, rule.page, 'document pages');
  }
  return out;
}
const QUICK = /\b45[ -]min|minutes? a day|\b(ten|five|fifteen|\d+)-minute (job|task|habit|routine)|\bin (just )?(\d+ )?(seconds|minutes)\b|effortless|quick fix|shortcut|in no time|skip the digging|for an hour\b|first hour/i;
// "saves you time" is fine when it's true (Philip, Dec 24, via HQ)
// "one click" may say how the button works (HQ, Dec 24); new copy doesn't lean on it
const FIRST_COMMENT_TEST = ['2027-w03-LI-process-employed', '2026-w52-LI-threejobs', '2026-w51-LI-firstline', '2026-w51-LI-stages'];
const NATIVE_UNTIL = '2026-11-28'; // posts through this date were scheduled natively (Philip, Nov 11 to 16) and stay as they are

let lib;
try {
  lib = JSON.parse(fs.readFileSync(path.join(ROOT, 'library.json'), 'utf8'));
} catch (e) {
  console.error(`library.json: ${e.message}`);
  process.exit(1);
}
if (!Array.isArray(lib)) {
  console.error('library.json: not an array');
  process.exit(1);
}

const seen = new Set();
for (const p of lib) {
  const id = p?.id ?? '(no id)';
  const keys = Object.keys(p ?? {});
  const missing = KEYS.filter((k) => !keys.includes(k));
  const extra = keys.filter((k) => !KEYS.includes(k) && !OPTIONAL.includes(k));
  if (missing.length) err(id, `missing ${missing.join(', ')}`);
  if (extra.length) err(id, `unknown field ${extra.join(', ')}`);
  if (missing.length) continue;

  if (seen.has(id)) err(id, 'duplicate id');
  seen.add(id);
  for (const [k, vals] of Object.entries(ENUMS)) if (!vals.includes(p[k])) err(id, `bad ${k} "${p[k]}"`);
  if (!/^\d{4}-w\d{2}$/.test(p.week)) err(id, `bad week "${p.week}"`);
  const undated = p.date === '' && (['replaced', 'retired'].includes(p.status) || /^UNDATED /m.test(p.notes ?? ''));  // no date in this repo (HQ, Dec 24)
  if (!undated && !/^\d{4}-\d{2}-\d{2}$/.test(p.date)) err(id, `bad date "${p.date}"`);
  if (!/^\d{2}:\d{2}$/.test(p.time)) err(id, `bad time "${p.time}"`);
  if (p.status === 'posted' && !p.postedVia) err(id, 'posted but postedVia is empty');
  if (p.notes.split('\n').some((l) => /^\s*(\d+[.)]|[-*•])\s/.test(l))) err(id, 'notes: one instruction per line, no numbering or bullets');
  const words = p.title.trim().split(/\s+/).length;
  if (words < 3 || words > 6) err(id, `title has ${words} words (3 to 6)`);

  // text: byte for byte with the first code block under "### <post id> ·" in the posts.md of the week it's filed in.
  // The id never changes: it keeps the week the post was first planned in, even after the post moves (2026-w49-LI-PH in 2027-w02).
  const m = /^(\d{4}-w\d{2})-(.+)$/.exec(id);
  const pid = m ? m[2] : null;
  const dir = weekDir(p.week);
  if (!pid) err(id, 'id must be "<week>-<post id>"');
  else if (m[1] > p.week) err(id, `id's week ${m[1]} is after the week it's filed in (${p.week}); posts only move later`);
  else if (!dir) err(id, `no posts.md for ${p.week}`);
  else {
    const sec = sections(`${dir}/posts.md`).get(pid);
    if (!sec) err(id, `no "### ${pid} ·" heading in ${dir}/posts.md`);
    else if (sec.dup) err(id, `"### ${pid}" appears twice in ${dir}/posts.md`);
    else if (sec.text === null) err(id, `unclosed code block in ${dir}/posts.md`);
    else if (sec.text !== p.text) {
      const a = sec.text, b = p.text;
      let k = 0;
      while (k < a.length && a[k] === b[k]) k++;
      err(id, `text differs from ${dir}/posts.md at character ${k}: posts.md ${JSON.stringify(a.slice(k, k + 40))} vs library ${JSON.stringify(b.slice(k, k + 40))}`);
    }
  }

  // files: relative to the repo root and present
  if (!Array.isArray(p.files)) err(id, 'files is not an array');
  else {
    p.files.forEach((f, i) => {
      if (typeof f?.path !== 'string' || typeof f?.alt !== 'string') return err(id, `files[${i}] needs path and alt`);
      if (f.path.startsWith('/') || f.path.includes('..')) err(id, `files[${i}] path must be relative to the repo root`);
      else if (!hasFile(f)) err(id, `missing file ${f.path}${f.commit ? ` at ${f.commit} (git fetch origin, then run again)` : ''}`);
    });
    if (p.format === 'document' && !p.files[0]?.path.endsWith('.pdf')) err(id, 'document post: the PDF must be listed first');
    if (['image', 'carousel', 'document', 'video'].includes(p.format) && p.files.length === 0) err(id, `${p.format} post with no files`);
  }

  const live = ['draft', 'approved'].includes(p.status);
  // Facebook stopped (Phil, Dec 24, via HQ): nothing new for the Page
  if (p.channel === 'facebook' && live && (p.date === '' || p.date > '2026-12-24')) err(id, 'Facebook stopped (Phil, Dec 24, via HQ): retire the row');
  // simple, never quick (Philip, Dec 24, via HQ; playbook section 1): no time claims, nothing that sounds effortless
  if (live && p.date >= '2026-12-24') {
    const said = [p.title, p.text, ...(p.files ?? []).map((f) => f?.alt ?? '')].join('\n').match(QUICK);
    if (said) err(id, `sounds quick or timed ("${said[0]}"): playbook section 1, "Simple, never quick"`);
  }
  const LINK = /https?:\/\/|getday60\.com|<[^>]*link[^>]*>/i;
  if (p.channel === 'linkedin' && live) {
    // a link only as the body's last line before the hashtags (HQ, Nov 19)
    const body = p.text.split('\n');
    while (body.length && (/^\s*$/.test(body.at(-1)) || /^(#\w+\s*)+$/.test(body.at(-1).trim()))) body.pop();
    // a guide post keeps its guide link in the body and still ends with the try link (playbook §5)
    const GUIDE_LINE = 'guide' in p ? new RegExp(`^https://getday60\\.com/guides/${String(p.guide).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\?`) : null;
    const at = body.map((l, i) => (LINK.test(l) && !(GUIDE_LINE && GUIDE_LINE.test(l.trim())) ? i : -1)).filter((i) => i >= 0);
    if (at.some((i) => i !== body.length - 1)) err(id, 'LinkedIn link is not the body\'s last line (before the hashtags)');
  }
  if (p.channel === 'linkedin' && live && p.date > NATIVE_UNTIL) {
    const fcTest = FIRST_COMMENT_TEST.includes(id);  // the link test (HQ, Dec 24): paid plan, Buffer posts the comment
    if (fcTest && !(p.firstComment && /first comment/i.test(p.text))) err(id, 'link test: needs a first comment, and the text must point to it');
    if (!fcTest && p.firstComment) err(id, 'LinkedIn first comment: only the link-test posts have one (HQ, Dec 24); leave firstComment empty');
    if (!fcTest && /first comment/i.test(p.text)) err(id, 'LinkedIn text points to a first comment (only the link-test posts may)');
    // Text only from Nov 19 (HQ); a video post is allowed from Dec 8 (HQ: the demo video on Phil's LinkedIn).
    if (!['text', 'video'].includes(p.format)) err(id, `LinkedIn is text only from Nov 19 (HQ; video allowed from Dec 8), not ${p.format}`);
  }

  // guide of the week: LinkedIn and Facebook link the guide with UTMs; Instagram's caption names getday60.com/guides
  if ('guide' in p) {
    const esc = (x) => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const url = new RegExp(`https://getday60\\.com/guides/${esc(String(p.guide))}\\?utm_source=${p.channel}&utm_medium=social&utm_campaign=\\d{4}-w\\d{2}&utm_content=[a-z0-9-]+`);
    if (!GUIDES.includes(p.guide)) err(id, `guide "${p.guide}" is not one of the ${GUIDES.length} guides in reading order (no comparison guides)`);
    else if (p.channel === 'instagram') {
      if (!/getday60\.com\/guides\b/.test(p.text)) err(id, 'guide post: the Instagram caption says the full guide is at getday60.com/guides');
    } else if (!url.test(p.text)) err(id, `guide post: the text links https://getday60.com/guides/${p.guide} with this channel's UTMs`);
  }
  if (p.firstComment !== p.firstComment.trim()) err(id, 'firstComment has leading or trailing whitespace');
  if ((/<[^>]*>/.test(p.firstComment) || (live && /<[^>]*>/.test(p.text))) && !/placeholder/i.test(p.notes)) {
    err(id, 'a placeholder in the text or first comment, but the notes don\'t say so');
  }
}

// sizes per channel and format, for every post still to post
const SAFE = path.join(ROOT, 'design-system', 'safe-area.json');
const safe = fs.existsSync(SAFE) ? JSON.parse(fs.readFileSync(SAFE, 'utf8')) : { files: {}, waived: {}, reelCovers: {} };
const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Chicago' }).format(new Date());
const toPost = lib.filter((p) => ['draft', 'approved'].includes(p?.status) && typeof p?.date === 'string' && p.date >= today);
// Jobs count (HQ, Dec 26): "millions of open jobs", never a number written ahead of time.
for (const p of toPost) {
  const words = [p.title, p.text, p.firstComment, ...(p.files || []).map((f) => f.alt)].join('\n');
  const m = words.match(/\b(half a million|(nearly |more than |over )?[\d.]+ million|[\d]{2,3},000)( open| live)? jobs\b/i);
  if (m) err(p.id, `"${m[0]}": write "millions of open jobs" (HQ, Dec 26; playbook §1)`);
}
// nothing at 6 PM CT or later on any channel, Instagram before 3 PM, undated drafts included (Phil, Dec 25; playbook §5)
for (const p of lib.filter((p) => ['draft', 'approved'].includes(p?.status) && p.postedVia !== 'native' && (!p.date || p.date >= today))) {
  const latest = p.channel === 'instagram' ? '15:00' : '18:00';
  if (p.time < latest) continue;
  const msg = `time ${p.time}: ${p.channel === 'instagram' ? 'Instagram goes out before 3 PM CT' : 'nothing goes out at 6 PM CT or later'} (Phil, Dec 25; playbook §5)`;
  // already in Buffer and before 6 PM: HQ moves it, so it's a warning until then
  if (p.time < '18:00' && /post [0-9a-f]{24}|Buffer ID: [0-9a-f]{24}/.test(p.notes)) console.log(`waiting on HQ: ${p.id}: ${msg}`);
  else err(p.id, msg);
}
let sizeOk = 0;
for (const p of toPost) {
  // a random minute inside the window, never a multiple of 5 (Philip, Nov 22; playbook §5), except posts Philip scheduled natively
  if (p.postedVia !== 'native' && Number(p.time.slice(3)) % 5 === 0) err(p.id, `time ${p.time}: the minute is a multiple of 5; pick one with scripts/pick_time.py (playbook §5)`);
  // "resume", never the accented spelling (Philip, Nov 25)
  if (/r[ée]sum[ée]/i.test(JSON.stringify(p)) && /[éÉ]/.test(JSON.stringify(p).match(/r[ée]sum[ée]/gi)?.join('') ?? '')) err(p.id, 'accented "resume" spelling: write "resume" (Philip, Nov 25)');
  // alt text says what each image is for, in 125 characters or less (playbook §10c)
  for (const f of p.files ?? []) if (typeof f.alt === 'string' && f.alt.length > 125) err(p.id, `alt text for ${f.path} is ${f.alt.length} characters (125 or less, playbook §10c)`);
  const bad = checkSizes(p);
  for (const b of bad) err(p.id, `size: ${b}`);
  // music in every video file except Instagram's, which gets a song from Instagram's library in Buffer (Phil and HQ, Dec 25)
  if (p.channel !== 'instagram' && p.format === 'video') {
    for (const f of (p.files ?? []).slice(0, 1)) {
      const b = hasFile(f) ? blob(f) : null;
      if (!b) continue;
      const tmp = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'd60-')), 'v.mp4');
      fs.writeFileSync(tmp, b);
      try { execFileSync('python3', [path.join(ROOT, 'scripts', 'music.py'), 'check', tmp], { stdio: 'pipe' }); }
      catch { bad.push('sound'); err(p.id, `${f.path} has no sound, or the check couldn't run: python3 scripts/music.py check (Phil, Dec 25)`); }
      finally { fs.rmSync(path.dirname(tmp), { recursive: true, force: true }); }
    }
  }
  // an Instagram Reel's cover: key content inside the center 1080x1440 the grid shows (HQ, Nov 22)
  if (p.channel === 'instagram' && p.format === 'video') {
    for (const f of (p.files ?? []).slice(1)) {
      const b = hasFile(f) ? blob(f) : null;
      if (!b) continue;
      const rec = safe.reelCovers?.[f.path];
      const sha = crypto.createHash('sha256').update(b).digest('hex');
      if (!rec || rec.sha256 !== sha) { bad.push('cover'); err(p.id, `${f.path} has no passing Reel-cover record (key content inside y 240 to 1680) in design-system/safe-area.json`); }
    }
  }
  if (!bad.length) sizeOk++;
}
const sizeLine = `sizes: ${toPost.length} post(s) still to post, ${sizeOk} at their channel's sizes`;

// One post a day on each platform (Philip, Nov 27: "there should only be one post a day on each platform"), and
// LinkedIn by weekday (Philip, Nov 27): H on Mon and Thu, Day60 on Tue and Fri, pipeline on Wed and Sun, none on Sat.
const LANE = { 0: 'pipeline', 1: 'h', 2: 'day60', 3: 'pipeline', 4: 'h', 5: 'day60', 6: null };
const perDay = new Map();
for (const p of toPost) {
  const k = `${p.channel} ${p.date}`;
  const unscheduled = p.status === 'draft' && /^UNSCHEDULED /m.test(p.notes ?? '');  // lost its slot, keeps its old date until it gets a new one (Dec 23)
  if (!unscheduled && !/HELD until the (launch|Product Hunt) date/.test(p.notes ?? '')) perDay.set(k, [...(perDay.get(k) ?? []), p.id]);  // held posts don't load (HQ, Dec 21)
  if (p.channel === 'linkedin' && !/Philip's own post/.test(p.notes ?? '')) {  // Philip's own posts are his (HQ, Dec 13)
    const want = LANE[new Date(`${p.date}T12:00:00Z`).getUTCDay()];
    if (want === null) err(p.id, `LinkedIn on a Saturday (${p.date}): no LinkedIn post on Saturday (playbook §4)`);
    // Philip, Dec 21 (via HQ): while a lane has nothing new, a Day60 post can fill an empty H day; H takes it back with news.
    else if (p.topic !== want && !(want === 'h' && p.topic === 'day60' && /Day60 fill \(H lane empty\)/.test(p.notes ?? ''))) err(p.id, `LinkedIn ${p.date} is a "${want}" day, but the post's topic is "${p.topic}" (Philip, Nov 27; playbook §4)`);
  }
}
// Link rule (HQ, Nov 30): every Day60 Instagram caption says "Link in bio" (a typed address may sit beside it, never
// in its place); every Day60 LinkedIn and Facebook post ends with the utm-tagged /try link, a tool or guide link before it.
// A post whose notes say "no link" (Phil's personal posts and greetings, HQ's ruling) or a Product Hunt post is exempt.
for (const p of toPost) {
  if (p.topic !== 'day60' || /no link/i.test(p.notes ?? '') || /-PH$/.test(p.id)) continue;
  if (p.channel === 'instagram' && !/link in bio/i.test(p.text)) err(p.id, 'Day60 Instagram caption without "Link in bio" (HQ, Nov 30)');
  if (p.channel !== 'instagram') {
    const last = (FIRST_COMMENT_TEST.includes(p.id) ? p.firstComment : p.text.split(/\n\n#/)[0]).trimEnd().split('\n').pop();
    const src = p.channel === 'linkedin-page' ? 'linkedin' : p.channel;  // the page posts on LinkedIn; utm_content tells it apart
    // a post about one free tool ends with that tool's link (HQ, Dec 25)
    const page = { '2026-w51-LI-resume': 'resume-builder', '2026-w53-LI-subject': 'message-checker' }[p.id] ?? 'try';
    if (!new RegExp(`^https://getday60\\.com/${page}\\?utm_source=${src}&utm_medium=social&utm_campaign=`).test(last)) err(p.id, `Day60 ${p.channel} post does not end with the utm-tagged /${page} link (HQ, Nov 30)`);
  }
}
// The link field holds one bare URL, the one in a Facebook or LinkedIn post's text (HQ, Dec 2): no backticks, no prose.
for (const p of toPost) {
  if (!p.link) continue;
  if (!/^https?:\/\/\S+$/.test(p.link)) err(p.id, `link field is not a bare URL: ${p.link.slice(0, 60)}`);
  else if (p.channel !== 'instagram' && !p.text.includes(p.link)) err(p.id, `link field is not the URL in the text: ${p.link.slice(0, 70)}`);
}
// The Day60 LinkedIn page channel is locked on Buffer's free plan (3 channels): its posts stay drafts (HQ, Dec 11).
// linkedin-page is live in Buffer (Phil, Dec 24, via HQ): only an approved post may be loaded.
for (const p of toPost) if (p.channel === 'linkedin-page' && p.postedVia && p.status !== 'approved') err(p.id, 'page post is in Buffer but not approved');
for (const [k, ids] of perDay) if (ids.length > 1) err(ids.join(', '), `two posts on ${k}: one post a day on each platform (Philip, Nov 27)`);
// No closing question on LinkedIn (Philip, Mon Dec 14, 2026, via HQ: "stop asking questions at the end of every LinkedIn
// post. ending with a strong statement or pure value is better."). The sentence that closes the body is a statement or a
// piece of value; the link line, the dated price lines and the hashtags after it don't count. Posts dated after Dec 14.
const TAILLINE = /^(https?:\/\/|#|Free sprints end|From January 11|Start yours before|The full |The guide:|The resume builder:|Try it|Then see)/;
const bodyEnd = (t) => {
  const paras = (t ?? '').split('\n\n');
  while (paras.length && paras[paras.length - 1].split('\n').every((l) => !l.trim() || TAILLINE.test(l.trim()))) paras.pop();
  return paras.length ? paras[paras.length - 1].trim() : '';
};
for (const p of toPost) {
  if (!['linkedin', 'linkedin-page'].includes(p.channel) || p.date <= '2026-12-14') continue;
  if (bodyEnd(p.text).endsWith('?')) err(p.id, `LinkedIn body ends on a question: "${bodyEnd(p.text).split('\n').pop().slice(-80)}" (Philip, Dec 14: end on a strong statement or pure value)`);
}
// No pricing-change posts (Philip, Dec 14, via HQ). "Free to try" is welcome where it fits and required nowhere
// (Philip, Dec 24, via HQ). No "Free sprints end"; no "$3 a day" or "$179" before Jan 11; from Jan 11 at most one
// passing "$3 a day". Pipeline and H posts and greetings with no link or product line are exempt. Checked through
// Jan 31 (the audited span); extend END when later posts get the same lines before they load.
const PRICE_END = '2027-01-31';
for (const p of toPost) {
  if (!['linkedin', 'linkedin-page', 'facebook', 'instagram'].includes(p.channel) || p.date <= '2026-12-14' || p.date > PRICE_END) continue;
  if (p.topic !== 'day60') continue;
  const t = p.text ?? '';
  if (/free sprints end/i.test(t)) err(p.id, '"Free sprints end": no pricing-change lines (Philip, Dec 14)');
  const per = (t.match(/\$\s?3 a day/gi) ?? []).length;
  if (p.date < '2027-01-11' && (per || /\$179/.test(t))) err(p.id, 'price before Jan 11 (Philip, Dec 14: no "$3 a day" or "$179" in free mode)');
  if (per > 1) err(p.id, '"$3 a day" more than once: one passing mention at most (Philip, Dec 14)');
}
// Free mode (HQ, Mon Dec 21): paid mode isn't set (freeSprintsEndOn cleared Dec 16; Philip picks the launch date), so no
// public post names a price, on any date (Philip, Dec 24, via HQ: no prices until HQ says so). Posts HELD until the launch date are exempt: they stay drafts and don't load.
for (const p of toPost) {
  if (/HELD until the launch date/.test(p.notes ?? '')) continue;
  const words = [p.text, p.firstComment, ...(p.files ?? []).map((f) => f.alt)].filter(Boolean).join('\n').replace(/https?:\/\/\S+/g, '');
  if (/\$\s?\d/.test(words) || /free sprints end/i.test(words)) err(p.id, `names a price in free mode (HQ, Dec 21): ${(words.match(/[^\n]*(\$\s?\d|free sprints end)[^\n]*/i) ?? [''])[0].slice(0, 80)}`);
}
// Pace (Philip, Dec 21, via HQ: "Day60 allows 3 new jobs a day. not a week"): never 3 a week as Day60's limit or pace.
for (const p of toPost) {
  const m = [p.title, p.text, p.firstComment, ...(p.files ?? []).map((f) => f.alt)].filter(Boolean).join('\n').match(/\b(3|three) (new |target )?jobs (a|per|this|each) week\b/i);
  if (m) err(p.id, `"${m[0]}": Day60 allows 3 new jobs a day, not a week (Philip, Dec 21)`);
}
// No people totals (Philip, Dec 23, via HQ): never multiply jobs by people, never give a people total for a sprint.
const PEOPLE_TOTAL = /\b(240|360)\b[^.\n]{0,20}\b(people|contacts|names)\b|\b\d+ (target |new )?jobs?,? (and|with|times|[x×]) \d{2,} (people|contacts|names)\b|\b\d{2,} (people|contacts|names) (in 60 days|(in|per|a|each|every) (a )?(60-day )?sprint)\b/i;
const SPRINT_60 = /\bup to (60|sixty)\b|\b(60|sixty) (target |new )?(jobs|roles) (in|per|a|each|every) (a |your |each )?(60|sixty|sprint)|\b(60|sixty) in a sprint\b/i;
for (const p of toPost) {
  const m = [p.title, p.text, p.firstComment, ...(p.files ?? []).map((f) => f.alt)].filter(Boolean).join('\n').match(PEOPLE_TOTAL);
  if (m) err(p.id, `"${m[0]}": no people total for a sprint; say "Add up to three jobs a day." (Philip, Dec 23)`);
  // A sprint holds up to 180 jobs (Philip, Dec 24, via HQ): 60 is never its limit.
  const j = [p.title, p.text, p.firstComment, ...(p.files ?? []).map((f) => f.alt)].filter(Boolean).join('\n').match(SPRINT_60);
  if (j) err(p.id, `"${j[0]}": 60 jobs is not a sprint's limit; it holds up to 180, up to three a day (Philip, Dec 24)`);
}
// No repeats (HQ, Dec 13, standing): never the same post text, or the same carousel, on the same channel within 60 days.
// A post counts once it has run or is set to run (posted or approved, or a draft still to post); a replaced one never ran.
// Same art: the two posts share at least half of the smaller one's files (one shared file for single images).
const REPEAT_OK = {
  '2026-w46-IG4-r2': 'HQ, Dec 13: already queued, too close to swap; leave it',
  '2026-w51-FB-touches': 'HQ, Dec 13: already queued, too close to swap; leave it',
};
const ran = lib.filter((p) => p && !['replaced', 'retired'].includes(p.status) && typeof p.date === 'string' && p.date !== '' && (p.status !== 'draft' || toPost.includes(p)));
const norm = (t) => (t ?? '').replace(/\s+/g, ' ').trim();
const art = (p) => (p.files ?? []).map((f) => f.path);
const dayNo = (d) => Date.parse(`${d}T12:00:00Z`) / 86400000;
for (const p of toPost) {
  if (REPEAT_OK[p.id]) continue;
  for (const q of ran) {
    if (q === p || q.channel !== p.channel || Math.abs(dayNo(q.date) - dayNo(p.date)) >= 60) continue;
    if (toPost.includes(q) && q.id < p.id) continue;  // a pair of future posts is reported once
    const a = art(p), b = art(q), shared = a.filter((x) => b.includes(x)).length;
    const sameText = norm(p.text) !== '' && norm(p.text) === norm(q.text);
    const sameArt = shared > 0 && shared >= Math.ceil(Math.min(a.length, b.length) / 2);
    const base = (x) => x.replace(/-r\d+$/, '');  // a recycle (-r2) is the same post as its original, re-rendered
    const sameArtOrRecycle = sameArt || (base(p.id) === base(q.id) && a.length > 1 && b.length > 1);
    if (sameText || sameArtOrRecycle) err(p.id, `repeats ${q.id} (${q.date}) on ${p.channel} within 60 days: ${sameText ? 'same text' : sameArt ? `${shared} shared file(s)` : 'a recycle of the same carousel'} (HQ, Dec 13: no repeats)`);
  }
}
// The $3-a-day push (HQ, Nov 30): no price in any post before Dec 15; the old prices ($79, $39) are gone; no coffee
// price lines; a post that names the new price carries utm_campaign=3aday on every getday60.com link.
for (const p of toPost) {
  const words = [p.text, p.firstComment, ...(p.files ?? []).map((f) => f.alt)].filter(Boolean).join('\n');
  if (p.date < '2026-12-15' && /\$\s?\d/.test(words)) err(p.id, `names a price before Dec 15 (HQ, Nov 30): ${words.match(/[^\n]*\$\s?\d[^\n]*/)[0].slice(0, 80)}`);
  if (/\$\s?(79|39)\b/.test(words)) err(p.id, 'old price ($79 or $39): a sprint is $179, a re-sprint $59 (HQ, Nov 30)');
  if (/(less|cheaper|cost|price) (than|of) (a|your|one) (cup of )?coffee/i.test(words)) err(p.id, 'coffee price line (HQ, Nov 30: no "less than a coffee" lines)');
  if (/\$179|under \$3 a day/i.test(words)) {
    for (const u of words.match(/https:\/\/getday60\.com\/\S*/g) ?? []) if (!/[?&]utm_campaign=3aday(&|$)/.test(u)) err(p.id, `${u.slice(0, 70)} names the new price without utm_campaign=3aday (HQ, Nov 30)`);
  }
}

// feed safe area
const feed = new Map();
for (const p of lib) {
  if (!['instagram', 'facebook'].includes(p.channel) || !['image', 'carousel'].includes(p.format)) continue;
  if (!['draft', 'approved'].includes(p.status) || p.date < today) continue;
  for (const f of p.files ?? []) {
    if (f.path.endsWith('.png') && fs.existsSync(path.join(ROOT, f.path))) feed.set(f.path, [...(feed.get(f.path) ?? []), p.id]);
  }
}
// The Nov 16 expand-step check is gone (Philip, Nov 18): posts publish through Buffer, which sends the full 4:5,
// so there is no phone-app step. The feed safe area below is what keeps every word visible.
const safeOk = [], waived = [];
for (const [file, ids] of feed) {
  const buf = fs.readFileSync(path.join(ROOT, file));
  const w = buf.readUInt32BE(16), h = buf.readUInt32BE(20);
  if (h <= w) { safeOk.push(file); continue; } // square or landscape: nothing to crop
  const rec = safe.files?.[file];
  const sha = crypto.createHash('sha256').update(buf).digest('hex');
  if (rec && rec.sha256 === sha && rec.grid) safeOk.push(file);
  else if (rec && rec.sha256 === sha) err(ids.join(', '), `${file} has no 3:4 grid check (key content inside x 34 to 1046): render it again with templates/render_many.js`);
  else if (safe.waived?.[file]) waived.push(`${file} (${ids.join(', ')}): ${safe.waived[file]}`);
  else err(ids.join(', '), `${file} (${w}x${h}) has no passing safe-area record: render it with templates/render_many.js (content inside y 150 to 1200)`);
}
const safeLine = `safe area: ${feed.size} feed PNG(s) still to post, ${safeOk.length} pass, ${waived.length} waived`;
if (waived.length) {
  console.warn(`${safeLine}. Waived (they cross y 150 to 1200; see design-system/safe-area.json):`);
  for (const x of waived) console.warn(`  ${x}`);
}

// Company tags on LinkedIn (Philip via HQ, Wed Dec 2, 2026: "I want linkedin posts tagging all companies mentioned in
// the post"). Every LinkedIn post still to post tags each company in linkedin-company-ids.md that it names, once, on the
// first match of one of the company's Match texts; each annotation sits exactly on its text. A "pending" row warns.
const tagRows = [];
{
  let on = false;
  for (const line of fs.readFileSync(path.join(ROOT, 'linkedin-company-ids.md'), 'utf8').split('\n')) {
    if (line.startsWith('| Company | Match |')) { on = true; continue; }
    if (!on) continue;
    if (!line.startsWith('|')) { if (tagRows.length) break; continue; }
    const c = line.trim().replace(/^\||\|$/g, '').split('|').map((x) => x.trim());
    if (/^-+$/.test(c[0])) continue;
    tagRows.push({ company: c[0], match: c[1].split(' / ').map((m) => m.trim()), id: c[2], vanityName: c[3], localizedName: c[4] });
  }
}
const esc = (m) => m.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const firstHit = (text, row) => {
  let best = null;
  for (const m of row.match) {
    const re = new RegExp(`(?<![A-Za-z0-9@#/._-])${esc(m)}(?![A-Za-z0-9])`);
    const mo = re.exec(text);
    if (mo && (!best || mo.index < best.start)) best = { start: mo.index, text: mo[0] };
  }
  return best;
};
const tagWarnings = [];
const TRIAL_TAGS = { '2026-w53-LI-google': ['1441'] };  // drop once linkedin-company-ids.md marks Google VERIFIED
for (const p of toPost.filter((x) => x.channel === 'linkedin')) {
  const anns = Array.isArray(p.annotations) ? p.annotations : [];
  if (!Array.isArray(p.annotations)) err(p.id, 'LinkedIn post without an annotations list (run gen.py)');
  for (const row of tagRows) {
    const hit = firstHit(p.text, row);
    if (!hit) continue;
    if (row.id === 'pending') { tagWarnings.push(`${p.id}: names ${row.company}, whose LinkedIn ID is pending (linkedin-company-ids.md)`); continue; }
    // HQ, Dec 2: the first mention is written as the page's exact name (Buffer refuses any other tagged text)
    const full = firstHit(p.text, { match: [row.localizedName] });
    if (!full) { err(p.id, `names ${row.company} ("${hit.text}" at ${hit.start}) but never as its exact LinkedIn name "${row.localizedName}" (HQ, Dec 2)`); continue; }
    if (hit.start < full.start) err(p.id, `first mention of ${row.company} is "${hit.text}" at ${hit.start}; write it as "${row.localizedName}" (HQ, Dec 2)`);
    const a = anns.find((x) => x.id === row.id);
    if (!a) err(p.id, `names ${row.company} without its LinkedIn tag (Philip, Dec 2)`);
    else if (a.start !== full.start || a.length !== row.localizedName.length) err(p.id, `${row.company} tag at ${a.start}+${a.length}, but "${row.localizedName}" first appears at ${full.start}`);
    else if (a.entity !== `urn:li:organization:${row.id}` || a.vanityName !== row.vanityName || a.localizedName !== row.localizedName) err(p.id, `${row.company} tag doesn't match linkedin-company-ids.md`);
  }
  for (const a of anns) {
    const row = tagRows.find((r) => r.id === a.id);
    // HQ, Dec 20: one Buffer-accepted trial tag ahead of verification (Google 1441 on LI-google only; HQ checks the live post Dec 29).
    if (!row && (TRIAL_TAGS[p.id] ?? []).includes(a.id)) { tagWarnings.push(`${p.id}: trial tag ${a.id} (${a.localizedName}), Buffer-accepted, confirm on publish`); continue; }
    if (!row) { err(p.id, `tag ${a.id} isn't in linkedin-company-ids.md`); continue; }
    if (p.text.slice(a.start, a.start + a.length) !== row.localizedName) err(p.id, `${row.company} tag text isn't its exact LinkedIn name "${row.localizedName}": "${p.text.slice(a.start, a.start + a.length)}"`);
  }
}
if (tagWarnings.length) {
  console.warn(`LinkedIn tags: ${tagWarnings.length} mention(s) of a company whose ID is pending:`);
  for (const w of tagWarnings) console.warn(`  ${w}`);
}

if (errors.length) {
  console.error(sizeLine);
  console.error(safeLine);
  console.error(`library.json: ${errors.length} problem(s)`);
  for (const e of errors) console.error(`  ${e}`);
  process.exit(1);
}
console.log(`library.json OK: ${lib.length} posts, text matches posts.md, every file exists; ${sizeLine}; ${safeLine}.`);
