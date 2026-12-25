"""TikTok videos made from approved Instagram cards and carousels: evergreen/tiktok/tt_*.mp4 (1080x1920, 30 fps, music in the file).

Same rules as build_tiktok.py: no footer, "getday60.com" on the last scene, and every word and Tick stays inside
x 48 to 900 and y 150 to 1550. The page is measured before it is recorded, and the build stops if anything is outside or overlaps.

Run from the repo root: python3 evergreen/build_tiktok_cards.py [name ...]
"""
import os, sys, tempfile
EV = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(EV)
sys.path[:0] = [os.path.join(ROOT, "design-system"), os.path.join(ROOT, "scripts")]
import music  # noqa
import reel  # noqa
from reel import page, sticker, spark, tick, check, lbl, RW, RH  # noqa
from grounds import INK_KEYLINES, GROUNDS  # noqa
from ds import *  # noqa

X, W, TOP, FLOOR = 60, 822, 250, 1540
DARK = (INK, COBALT)


def H(t, size=128):
    return f'<div class="d" style="font-size:{size}px;margin-bottom:44px">{t}</div>'


def P(t, size=52):
    return f'<div style="font-size:{size}px;font-weight:600;line-height:1.28;margin-bottom:44px">{t}</div>'


def T(t, bg=PINK):
    return f'<div style="margin-bottom:44px"><span class="sticker" style="background:{bg};color:{INK};font-size:30px">{t}</span></div>'


def F(t):
    """Lime highlight, ink text on any ground."""
    return f'<span class="fill" style="color:{INK}">{t}</span>'


def C(*rows, size=50):
    body = "".join(f'<div style="margin-bottom:{0 if i == len(rows) - 1 else 22}px">{r}</div>' for i, r in enumerate(rows))
    return f'<div class="card" style="color:{INK};padding:36px 40px;margin-bottom:44px;font-size:{size}px;font-weight:600;line-height:1.26">{body}</div>'


def ok(t):
    return f'<div style="display:flex;gap:20px;align-items:center">{check(50)}<span>{t}</span></div>'


def no(t):
    return f'<div style="display:flex;gap:20px;align-items:center">{check(50, False)}<span>{t}</span></div>'


def N(n, title, sub="", size=58):
    s = f'<div style="font-size:42px;font-weight:600;line-height:1.28;margin-top:12px">{sub}</div>' if sub else ""
    return (f'<div style="display:flex;gap:30px;align-items:flex-start;margin-bottom:40px">'
            f'<div class="step d" style="flex:none;color:{INK};width:100px;height:100px;font-size:54px">{n}</div>'
            f'<div style="padding-top:14px"><div class="d" style="font-size:{size}px;line-height:1.04">{title}</div>{s}</div></div>')


URL = '<div class="btn" style="font-size:46px">getday60.com</div>'


def url(path=""):
    return URL.replace("getday60.com", "getday60.com" + path)


def sc(bg, *parts, pose=None, w=300):
    col = {INK: CREAM, COBALT: WHITE}.get(bg, INK)
    t = ""
    if pose:
        t = (f'<div class="tk" style="position:absolute;right:{RW - 890}px;top:{FLOOR - round(w * 1.18)}px;display:flex;align-items:flex-end">'
             f'{tick(pose, w, "flex:none")}</div>')
    body = f'<div class="flow" style="position:absolute;left:{X}px;top:{TOP}px;width:{W}px;color:{col}">{"".join(parts)}</div>{t}'
    return page((INK_KEYLINES if bg in DARK else "") + body + spark(800, 165, 64, WHITE if bg in (PINK, MINT, CORAL, LIME, COBALT) else PINK), RW, RH, bg)


def steps(items, k, **kw):
    return "".join(N(i, *x, **kw) for i, x in enumerate(items[:k], 1))


EX = T("Illustrative example", MUTED)
THREE = C("One problem their team has.", "One line of proof.", F("One easy question."))

PEOPLE = [("The hiring manager", MINT, "Name their problem.", "One problem their team has (the posting usually tells you). One line of proof you can help. One easy question.", "pointing"),
          ("Their boss", PINK, "Lead with their goal.", "They approved the role. Say why their team's goal is the one you want to work on. Keep it shorter.", "waving"),
          ("Someone on the team", MINT, "Ask one real question.", "They know what the job is really like. Ask about the work, not for a favor.", "thinking"),
          ("The recruiter", PINK, "Make the fit easy.", "Say you applied and why: the role, one line on fit, and when you're free to talk.", "waiting")]

HM = [("Read the posting twice.", "Once for the job, once for the people. Look for the team, a \u201creports to\u201d line, any names and the level.", "thinking"),
      ("Check the company's own pages.", "Team pages, announcements and the blog. Someone who announced a new team is a strong lead.", "pointing"),
      ("Search LinkedIn yourself.", "Open the company's page, then People. Try a short title: manager, director, head of.", "running"),
      ("Confirm before you write.", "They still work there, and their title fits the team in the posting.", "waving")]

FIVE = [("Pick a job you'd take.",), ("Find the 4 people closest to the hire.",), ("Write each one a short note.",),
        ("Follow up on day 2 and day 7. Then stop.",), ("Prepare for the conversation.",)]

YOU = [("What you do now.", "\u201cI run support for a small software team.\u201d"),
       ("One thing you fixed.", "\u201cOur reply queue was two days long. I got it under one.\u201d"),
       ("Why this job.", "\u201cYou're building a support team from scratch, and that's the part I like.\u201d")]

FILE = [("Wait about a month.",), ("Look for one new thing.", "A new posting, a new team, news they shared."),
        ("Send three lines to the hiring manager.", "What you saw, one line of proof, one easy question.")]

V = {
    "lastcall": [
        (sc(INK, T("Last call"), H("The application portal is closed for the night."), pose="waiting", w=330), 3.2),
        (sc(PINK, H("It isn't.", 150), H("But let's pretend.", 150), pose="thinking", w=330), 2.4),
        (sc(MINT, H("You don't need a big plan tonight.", 120), H("You need a night off.", 120), pose="celebrating", w=330), 3.4),
        (sc(CREAM, H("Monday is soon enough.", 112), C("One job you'd say yes to.", "One person who decides.", F("One short note.")), pose="pointing"), 4.2),
        (sc(INK, H(f"Happy New Year.", 150), P("From Tick and everyone at Day60."), URL, pose="celebrating", w=330), 3.2)],
    "sixtydays": [
        (sc(PINK, T("Job search habits", WHITE), H("60 days.", 170), H("Not 60 perfect days.", 150), pose="running", w=330), 3.0),
        (sc(CREAM, H("Some days are hard.", 120), C("The morning after a rejection."), pose="waiting"), 2.8),
        (sc(CREAM, H("Some days are hard.", 120), C("The morning after a rejection."), C("The week nobody writes back."), pose="waiting"), 2.8),
        (sc(MINT, H("On those days, aim small.", 124), C("One job.", "One short note.", "One person close to the hire."), pose="pointing"), 4.2),
        (sc(INK, H(f"Save this for a slow day.", 140), P("Then pick one job and send one message."), URL, pose="celebrating", w=330), 3.6)],
    "findhm": [
        (sc(LIME, T("Save this", WHITE), H("How to find the hiring manager for a job.", 132), pose="thinking", w=330), 3.0)]
        + [(sc(CREAM, N(i, a, size=76), P(b, 54), pose=p), 4.8) for i, (a, b, p) in enumerate(HM, 1)]
        + [(sc(INK, H("Then write one short message.", 124), P("The full guide has every step and an example. It's free."), url("/guides"), pose="celebrating"), 3.8)],
    "ats": [
        (sc(CORAL, T("Myth check", WHITE), H("The robot didn't reject you.", 156), pose="pointing", w=330), 2.8),
        (sc(CREAM, H("Most tracking systems store applications.", 104), P("Recruiters search them by keyword when they're ready to look."), pose="thinking"), 4.4),
        (sc(CREAM, H("What can screen you out early? The form.", 104), C("Work authorization", "Location", "Years of experience"), P("Not your font."), pose="waiting", w=260), 4.8),
        (sc(MINT, H("What helps:", 130), C("The posting's own words, where they're true for you."), C("A person who knows you applied."), pose="pointing"), 4.6),
        (sc(INK, H(f"Find the hiring manager.", 124), H(F("Send a short note."), 104), URL, pose="celebrating", w=330), 3.6)],
    "checker": [
        (sc(PINK, T("Free tool", WHITE), H("Would Tick let<br>you send it?", 122), pose="thinking", w=330), 2.8),
        (sc(CREAM, T("Example: invented message", MUTED), C("\u201cI hope this email finds you well! I wanted to reach out because I recently applied for the Account Executive position and I am very passionate about sales\u2026\u201d", size=52), H("Sound familiar?", 96), pose="waiting", w=280), 5.0),
        (sc(CORAL, H("7 things to fix.", 130), C(no("12-word subject line"), no("Starts with \u201cI\u201d"), no("No clear question"), no("One long block"), no("No sign-off"), no("Two em dashes"), no("\u201cI wanted to reach out\u201d"), size=48), pose="pointing", w=230), 5.6),
        (sc(CREAM, T("Example: from the rewrite", MUTED),
            C(lbl("One line about their team"), "Your team is opening mid-market accounts across Denver this quarter.", size=44),
            C(lbl("One line of proof"), "Last year I built a territory like that from zero to $1.2M in signed contracts.", size=44),
            C(lbl("One clear question"), "Would a 15-minute call next Tuesday or Wednesday work for you?", size=44), pose="running", w=180), 7.2),
        (sc(INK, H("Check it before you send it.", 124), P("Free, no sign-up. Tick checks the rules, not the facts, so make sure every detail is true.", 46), url("/message-checker").replace("46px", "40px"), pose="celebrating"), 4.6)],
    "underreview": [
        (sc(PINK, T("Application status", WHITE), H("Under review.", 170), pose="waiting", w=330), 2.6),
        (sc(PINK, T("Application status", WHITE), H("Under review.", 170), C("Last updated: about six weeks ago.", size=42), pose="waiting", w=330), 3.0),
        (sc(CREAM, H("The portal can't tell you much.", 116), H("A person makes the call.", 116), pose="thinking", w=330), 3.4),
        (sc(MINT, H("So write to the hiring manager.", 112), THREE, pose="pointing"), 4.6),
        (sc(INK, H("Don't wait on the portal.", 140), P("Day60 finds the 4 people closest to the hire. You send every message."), URL, pose="running", w=330), 3.8)],
    "whichperson": [
        (sc(INK, T("The part they left out"), H("Email the person.", 150), H(F("But which one?"), 112), pose="thinking", w=330), 3.0)]
        + [(sc(CREAM, T(who, c), H(a, 116), C(b), pose=p), 4.8) for who, c, a, b, p in PEOPLE]
        + [(sc(INK, H("Short. Plain. Sounds like you.", 130), P("Day60 finds all 4 for one job and drafts a first note to each. You make it yours and send it."), URL, pose="celebrating"), 4.4)],
    "yourself": [
        (sc(COBALT, T("Interview tip"), H("\u201cTell me about yourself.\u201d", 160), pose="waving", w=330), 2.6),
        (sc(CREAM, H("They don't need the whole story.", 116), H("Three sentences will do.", 116), pose="pointing", w=330), 3.0)]
        + [(sc(CREAM, EX, steps(YOU, k), pose="thinking" if k < 3 else "pointing", w=250), 4.0 if k < 3 else 5.0) for k in (1, 2, 3)]
        + [(sc(INK, H("Then stop.", 150), H("Let them ask.", 130), P("Write your three sentences today."), URL, pose="celebrating"), 3.6)],
    "threetouches": [
        (sc(MINT, T("Save this", WHITE), H("3 touches.", 170), H("Then stop.", 170), pose="running", w=330), 2.8),
        (sc(CREAM, T("Day 0", LIME), H("The first note.", 124), C("Their problem, one line of proof, one easy ask."), pose="pointing"), 4.0),
        (sc(CREAM, T("Day 2", LIME), H("The nudge.", 124), C("Two lines. Add something new: a number, a link, a sharper question."), pose="running"), 4.2),
        (sc(CREAM, T("Day 7", LIME), H("The last word.", 124), C("Close kindly and leave the door open. People remember who made it easy to say no."), pose="waving"), 4.6),
        (sc(INK, H("Send one, and you miss the people who were only busy.", 92), H("Send ten, and you get muted.", 92), URL, pose="thinking"), 5.0)],
    "onfile": [
        (sc(COBALT, T("Good news", WHITE), H("\u201cWe'll keep your resume on file.\u201d", 140), pose="celebrating", w=330), 3.0),
        (sc(PINK, H("The file is doing fine.", 130), C("It has a drawer.", "A view of the parking lot.", "No visitors."), pose="waiting"), 4.4),
        (sc(CREAM, H("Don't wait on the drawer.", 100), steps(FILE, 3), pose="pointing", w=250), 6.2),
        (sc(INK, H("A no for one job isn't a no from the company.", 116), URL, pose="running", w=330), 4.0)],
    "fivesteps": [
        (sc(LIME, T("Your job search", WHITE), H("Five steps you can run again.", 156), pose="running", w=330), 2.8)]
        + [(sc(CREAM, steps(FIVE, k, size=62), pose="pointing" if k % 2 else "thinking", w=230), 2.6) for k in (1, 2, 3, 4)]
        + [(sc(CREAM, steps(FIVE, 5, size=62), pose="celebrating", w=230), 4.0),
           (sc(INK, H(f"Next job?<br>Back to {F('step 1.')}", 124), P("A good coach helps. The process is still yours."), URL, pose="celebrating"), 4.0)],
}

NEVER = ["Apply for you", "Send a message without you", "Log in to your LinkedIn", "Mass-message strangers", "Stuff your resume with keywords"]
END = "Day60 finds the 4 people closest to the hire. You send every message."
V.update({
    "sticky": [
        (sc(PINK, T("Monday", WHITE), H("Monday's whole plan fits on a sticky note.", 124), pose="pointing", w=330), 2.8)]
        + [(sc(LIME, steps([("Pick one job.",), ("Find the hiring manager.",), ("Send three lines.",)], k, size=78), pose="waving" if k < 3 else "celebrating"), 2.4 if k < 3 else 3.4) for k in (1, 2, 3)]
        + [(sc(INK, H("Bad handwriting still counts.", 136), URL, pose="celebrating", w=330), 3.0)],
    "dearteam": [
        (sc(INK, H("\u201cDear Hiring Team,\u201d", 160), pose="waving", w=330), 2.4),
        (sc(CORAL, H("People on the Hiring Team who think it's for them:", 104), pose="waiting", w=330), 3.0),
        (sc(CORAL, H("People on the Hiring Team who think it's for them:", 104), H("Zero.", 220), pose="waiting", w=330), 2.4),
        (sc(CREAM, H("A message to everyone lands with no one.", 116), P("Find the hiring manager's name. Write to that one person."), pose="pointing", w=330), 4.2),
        (sc(INK, H("Put a name on it.", 150), P(END), URL, pose="celebrating", w=330), 3.8)],
    "phonetest": [
        (sc(MINT, T("Before you hit send", WHITE), H("The phone-screen test.", 156), pose="pointing", w=330), 2.6),
        (sc(CREAM, H("Read your message on your phone.", 120), pose="thinking", w=330), 2.8),
        (sc(CREAM, H("Read your message on your phone.", 120), H(F("Have to scroll? Cut it."), 76), pose="pointing", w=330), 3.2),
        (sc(PINK, H("They may read it between meetings.", 116), P("On that same small screen. A note that fits gets read to the end."), pose="running", w=330), 4.4),
        (sc(INK, H("Cut until it fits on one screen.", 128), URL, pose="celebrating", w=330), 3.4)],
    "rounds": [
        (sc(COBALT, H("Final round.", 170), pose="celebrating", w=330), 2.2),
        (sc(COBALT, H("Final round.", 170), H("Round 7 of 9.", 104), pose="waiting", w=330), 2.8),
        (sc(CREAM, H("On the first call, ask two things.", 112), steps([("How many rounds are there?",)], 1, size=66), pose="pointing"), 3.4),
        (sc(CREAM, H("On the first call, ask two things.", 112), steps([("How many rounds are there?",), ("Who makes the final call?",)], 2, size=66), pose="pointing"), 3.4),
        (sc(INK, H("Make sure that person knows you before round 7.", 102), URL, pose="running", w=330), 4.0)],
    "newname": [
        (sc(PINK, T("Changing careers?", WHITE), H("Your old job may have a new name.", 136), pose="thinking", w=330), 3.0),
        (sc(CREAM, EX, C(lbl("You say"), "Trained the new hires", size=56), C(lbl("They say"), F("Onboarding"), size=56), pose="pointing"), 3.8),
        (sc(CREAM, EX, C(lbl("You say"), "Kept the regulars happy", size=56), C(lbl("They say"), F("Account management"), size=56), pose="pointing"), 3.8),
        (sc(MINT, H("How to find their words:", 104), steps([("Open three postings.",), ("Underline the words in all three.",), ("Write where you've done that.",)], 3), pose="thinking", w=260), 5.4),
        (sc(INK, H("A match? Use their word.", 120), H("No match? Leave it off.", 100), URL, pose="celebrating"), 4.0)],
    "never": [
        (sc(CORAL, H(f"Things Day60 will never do:", 156), pose="waving", w=330), 2.6)]
        + [(sc(CREAM, H("Day60 will never:", 104), C(*[no(x) for x in NEVER[:k]], size=46), pose="pointing" if k < 5 else "celebrating"), 1.9 if k < 5 else 3.2) for k in (1, 2, 3, 4, 5)]
        + [(sc(INK, H("What it does:", 130), P("Finds the 4 people closest to the hire. Drafts a note to each. You send it.", 48), URL, pose="running", w=330), 4.2)],
    "firstline": [
        (sc(LIME, T("Your first line", WHITE), H("Is it about you? Or about them?", 146), pose="thinking", w=330), 2.8),
        (sc(CREAM, EX, C(lbl("About you"), no("\u201cI'm a hard worker with eight years of experience.\u201d"), size=52), pose="waiting"), 3.6),
        (sc(CREAM, EX, C(lbl("About them"), ok("\u201cSaw your team is opening a second support office this spring.\u201d"), size=52), pose="pointing"), 4.2),
        (sc(MINT, H("Then two more lines.", 116), C("One line of proof you can help."), C("One easy question."), pose="pointing"), 3.8),
        (sc(INK, H("Start with them.", 150), P("Rewrite the first line of your next message."), URL, pose="celebrating", w=330), 3.6)],
    "piles": [
        (sc(COBALT, H("Sort your jobs into three piles.", 140), pose="pointing", w=330), 2.6),
        (sc(CREAM, T("Pile 1", LIME), H("Write this week.", 124), P("You want it, and you haven't written to a person yet."), pose="running"), 3.8),
        (sc(CREAM, T("Pile 2", LIME), H("Wait.", 124), P("You've written, and the follow-up date is set."), pose="waiting"), 3.6),
        (sc(CREAM, T("Pile 3", LIME), H("Let go.", 124), P("You wouldn't say yes, or you've followed up and it's quiet."), pose="waving"), 3.8),
        (sc(INK, H("The third pile makes room for the first.", 120), P("Move one job to \u201clet go\u201d today. You're allowed."), URL, pose="celebrating"), 4.4)],
    "entrylevel": [
        (sc(PINK, H("Entry level.", 160), pose="celebrating", w=330), 2.0),
        (sc(PINK, H("Entry level.", 160), H("Five years required.", 116), pose="waiting", w=330), 2.4),
        (sc(CORAL, H("Must have started in middle school.", 136), pose="waiting", w=330), 2.8),
        (sc(CREAM, H("Check the first three duties, not the years.", 104), C("Can you do them now?", "Can you show one time you did something close?", "Can you say both in three lines?", size=46), pose="thinking"), 5.4),
        (sc(INK, H("Yes?<br>Write to the hiring manager.", 124), URL, pose="running", w=330), 3.4)],
    "problems": [
        (sc(MINT, H("A job posting is a list of problems.", 146), pose="thinking", w=330), 2.8),
        (sc(CREAM, H("Read the first three duties.", 112), P("What goes wrong when nobody is doing them?"), pose="thinking", w=330), 3.8),
        (sc(CREAM, H("Pick the one you've dealt with before.", 112), P("That's what your note is about."), pose="pointing", w=330), 3.6),
        (sc(CREAM, EX, C("\u201cYou're hiring for renewals. Is the harder part the timing or the pricing talk?\u201d", size=56), pose="waving"), 4.6),
        (sc(INK, H("Open one posting. Circle the duty you know best.", 112), URL, pose="celebrating", w=330), 3.8)],
    "question": [
        (sc(COBALT, T("Interview tip"), H("\u201cAny questions for us?\u201d", 156), pose="waving", w=330), 2.6),
        (sc(CREAM, H("Ask about the work. You'll get a real answer.", 108), pose="pointing", w=330), 3.4)]
        + [(sc(CREAM, steps([("What would make the first 90 days a success?",), ("What's the team stuck on right now?",), ("What did the last person in this role do really well?",)], k, size=64), pose="thinking", w=260), 3.4) for k in (1, 2, 3)]
        + [(sc(INK, H("Write the answer down.", 130), P("It's the best material you'll have for your thank-you note."), URL, pose="celebrating"), 4.0)],
    "which": [
        (sc(INK, H("Which would you answer?", 156), P("Both are the last line of a first message to a hiring manager."), pose="thinking", w=330), 3.6),
        (sc(CREAM, T("A", PINK), EX, C("\u201cWould you have 30 minutes this week to tell me about opportunities on your team?\u201d", size=58), pose="waiting", w=330), 4.0),
        (sc(CREAM, T("B", MINT), EX, C("\u201cIs onboarding or renewals the bigger fire on your team right now?\u201d", size=58), pose="pointing", w=330), 4.0),
        (sc(LIME, H("A or B?", 200), P("Tell us in the comments."), pose="waving", w=330), 3.0),
        (sc(INK, H("End with a question they can answer in one line.", 112), URL, pose="celebrating", w=330), 4.0)],
    "attach": [
        (sc(PINK, H("Attached: resume, cover letter, portfolio, references.", 116), pose="running", w=330), 3.0),
        (sc(PINK, H("Opened: none.", 160), pose="waiting", w=330), 2.4),
        (sc(CREAM, H("To a stranger, a file is work.", 120), P("Put the reason to talk in the message."), pose="pointing", w=330), 3.8),
        (sc(MINT, H("Three lines.<br>No attachments.", 108), THREE, pose="pointing"), 4.2),
        (sc(INK, H("They'll ask for your resume.", 128), P("That's a good sign, and a good time to send it."), URL, pose="celebrating", w=330), 4.0)],
    "day2": [
        (sc(CORAL, T("Day 2", WHITE), H("\u201cJust checking in.\u201d", 160), pose="waving", w=330), 2.4),
        (sc(CREAM, H("That gives them nothing to answer.", 120), pose="waiting", w=330), 2.8),
        (sc(CREAM, H("Bring one new thing:", 112), C("Something you read about their team"), C("Something you finished since you wrote"), C("A better question"), pose="pointing", w=260), 5.0),
        (sc(MINT, T("Example: invented", WHITE), C("\u201cI read that you're opening a second support site. Is hiring or training the harder part?\u201d", size=56), pose="pointing"), 5.0),
        (sc(INK, H("One new thing. One question. Send it.", 124), URL, pose="celebrating", w=330), 3.8)],
})

MEASURE = r"""
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
let bad=0;for(const f of process.argv.slice(2)){await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const o=[];const fl=document.querySelector('.flow').getBoundingClientRect();
document.querySelectorAll('.flow *, .tk, .tk *').forEach(e=>{if(e.closest('svg')&&e.tagName!=='svg')return;const q=document.createRange();q.selectNodeContents(e);const r=e.getBoundingClientRect(),t=q.getBoundingClientRect();
const R=Math.max(r.right,t.right),B=Math.max(r.bottom,t.bottom);if(r.width&&(r.left<48||R>900||r.top<150||B>1550))o.push([e.className||e.tagName,(e.textContent||'').slice(0,30),Math.round(r.left),Math.round(R),Math.round(r.top),Math.round(B)])});
const k=[...document.querySelectorAll('.tk > *')].map(e=>e.getBoundingClientRect());const leaf=[...document.querySelectorAll('.flow > *')].map(e=>{const l=e.lastElementChild;const r=e.getBoundingClientRect();return r});
for(const a of k)for(const e of leaf)if(e.bottom+12>a.top&&e.right>a.left)o.push(['OVERLAP',Math.round(e.bottom),Math.round(a.top)]);return o});
if(r.length){bad=1;console.log(f.split('/').pop(),JSON.stringify(r))}}await b.close();process.exit(bad)})()
"""

if __name__ == "__main__":
    import subprocess
    want = sys.argv[1:] or list(V)
    tmp = tempfile.mkdtemp()
    js = os.path.join(tmp, "m.js"); open(js, "w").write(MEASURE)
    fs = []
    for n in want:
        for i, (h, _) in enumerate(V[n]):
            f = os.path.join(tmp, f"{n}_{i}.html"); open(f, "w").write(h); fs.append(f)
    if subprocess.run(["node", js] + fs).returncode:
        sys.exit("outside the safe area or overlapping: fix before recording")
    for j, n in enumerate(want):
        out = os.path.join(EV, "tiktok", f"tt_{n}.mp4")
        reel.make_reel([(f"s{i}", h, d) for i, (h, d) in enumerate(V[n])], out, os.path.join(tmp, n))
        music.add(out, list(music.TRACKS)[j % len(music.TRACKS)], out)  # neighbors differ; stops if the result is silent
