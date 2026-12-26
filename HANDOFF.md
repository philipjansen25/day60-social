# Handoff: Day60 Social, Mon Nov 23, 2026 (about 12:45Z)

## Social's memory (from Wed Dec 9, 2026; Agent Builder's ask)

This file is Social's memory, kept up to date. `playbook.md` stays the rulebook: each rule there has its date and who decided. This section holds the brief, the rules learned lately, open items and a short run log. Everything under it is history from Nov 23 on. Public repo: rules and run log only, no personal data, no private doc IDs.

### Brief (Agent Builder, Dec 9: it records today's work and widens nothing)

- **Objective:** one post a day per platform that brings visitors.
- **Number:** visits and starts from social, per week.
- **May do alone:**
  - Write posts, images and alt text in this repo.
  - Draft Post Library change requests; write a post's `notes` only (never `log`, `text` or `status`).
  - Read Buffer, never write it: a SCHEDULE message goes to HQ (HQ, Nov 27; reconfirmed Dec 8).
  - Reddit: one F5Bot Gmail search a run, one fetch try a run (every try refused since Nov 27, so replies come from the excerpt), at most 3 reply drafts a Central-time day to `meta/reddit`, never r/GetEmployed, r/recruitinghell or r/resumes.
  - One one-time Friday top-up (send_later) when Wednesday's queue can't reach Sunday's run plus a day.
- **Escalate to HQ:** every post or edit before Buffer; an edit that breaks a rule; an empty H day or empty posting day; any Buffer write, post, comment, vote or message.
- **Schedule:** top-up Sun and Wed at 4:17 PM CT (`trig_01NBwYS4gtKSrg8XFyeJpyDY`); Reddit and change requests daily at 6:15 AM CT (1:15 PM retired Dec 21) (`trig_018wi3VCZezxtnenMCk17Xvd`).
- **Run shape (Phil's approval Dec 21, via Agent Builder):** Read the Day60 Operating Core first, before this file; find it in Drive by its title. Open the Operating Brain only for a ruling or history the Core doesn't have. The run prompts still name a daily Brain read; this line replaces it (HQ, Dec 21: leave the prompts as they are). Reddit runs message HQ only when their prompt says to; the top-up's result line stays its BUFFER line.

### Rules learned lately (date, who decided; detail in the playbook)

- Dec 25, Phil, via HQ: "There's no sound on the TikTok post. Every reel or story or any post that makes sense should have music". TikTok, X and LinkedIn videos carry music in the file (`scripts/music.py`, five public-domain tracks); run its `check` before every hand-over, silent fails. Instagram Reels: HQ adds library music in Buffer, so say the file is silent. Playbook, TikTok section.
- Dec 25, Phil, via HQ: new copy says "Phil used this playbook to land jobs at Outreach, ClickUp, Deel and Google." Don't name the boot camp, don't write "every job since", no company logos. Approved posts keep their words. Playbook §1.
- Dec 25, Phil, via HQ: "Reschedule instagram to before 3pm. Anytime after 6pm is too late for a social post. Unless you can back it with data." Nothing on any channel at 6 PM CT or later; Instagram before 3 PM. Playbook §5, `pick_time.py` and check-library carry it. HQ moved the late posts in Buffer (times only); the library's Instagram rows match (`scripts/library/batch_dec25e.py`). Our numbers show no difference by time, so never write that earlier is better. Weekly read: compare reach by time of day once a channel has 20 or more posts in each band, and send HQ the numbers if later posts clearly win.
- Dec 25, HQ: a LinkedIn post about one free tool links to that tool, not /try, with the same tags (LI-resume, LI-subject). Instagram posts about the resume builder say "tap the link in bio and choose Free tools". Buffer can post a LinkedIn first comment since Dec 24; only the four link-test posts use one.
- Dec 25, Phil, via HQ: "Schedule 46 and fix 2". 25 TikToks, 14 X posts and 7 page posts are in Buffer; Social read all 46 back (text, time, tag, picture or video) and all match. Their words, dates and Buffer IDs are on the private approval page, not here. The two fixes are LI-varemail and IG-howreel (`scripts/library/batch_dec25c.py`). The next X, TikTok and page batch goes to HQ for Phil's yes by Sun Jan 17; the private page says where each channel runs out.
- Dec 25, HQ: never write "every job has 4 people who decide" in new copy. The recruiter and a teammate don't decide. Write "4 people are close to every hire" or "the four people closest to the hire".
- Dec 25, Phil, via HQ: "Schedule all 32 posts". HQ loaded them (8 LinkedIn, 2 page, 22 Instagram; `scripts/library/batch_dec25b.py`). Social read Buffer back: all 32 there, text, times, tags and slide counts match. Nothing in the library waits for his yes from that list any more. LI-threejobs, LI-firstline and LI-stages carry their link in the first comment, like LI-process-employed.
- Dec 25, Phil, via HQ: "the LI page posts 3 days a week, m-f. try different days and times m-f but always 3x a week". This replaces the page's 2 a week in every line below. Vary the openings too: no more "About 1 in N of the threads we read" for now. HQ holds the page's dates; the day-and-time record is on a private page.
- Dec 25 (Dec 24, near midnight CT), Phil, via HQ: X, TikTok and the Day60 LinkedIn page start posting right away, and "tiktok and X both post every day". Cadence a week: LinkedIn 6, Instagram 7, X 7, TikTok 7, page 2. HQ wrote the holiday openings and moved the dates in Buffer; LIP-notyet and LIP-switch are undated here because HQ holds their dates (`scripts/library/batch_dec25.py`). Social built the next 25 TikTok videos (`evergreen/build_tiktok_cards.py`, files `evergreen/tiktok/tt_*.mp4`), 14 X posts and 2 page posts. All of them wait for Phil's own yes, passed on by HQ; the words and dates are on a private page, not in this repo. TikTok rules, X rules and the cadence table are in the playbook. This beats the older line below about the next batch.
- Dec 24 (near midnight CT), HQ: loaded 6 LinkedIn and 6 page posts (`scripts/library/batch_dec24i.py`; Social read Buffer back, all 12 match). 32 posts are back to `draft` until Phil's own yes: 8 LinkedIn, 2 page (ghosted, firsthour) and all 22 Instagram. HQ's approval alone no longer counts for these; never put them in a SCHEDULE until HQ passes on his yes. Eight theme tags live in Buffer; every new block names one. One LinkedIn post tests the link in the first comment (`FIRST_COMMENT_TEST` in check-library). The Facebook Page is retired for good. Leave the Google tag off until HQ's Dec 29 check.
- Dec 24 (late evening CT), Phil, via HQ: yes to the social plan. X and TikTok are live channels: HQ scheduled the first batch (14 X posts, 6 TikToks; Social read Buffer back, all 20 there). TikTok posts go out with "your own brand" on. The Day60 LinkedIn page runs 2 posts a week, approved posts only, in Day60's voice, never "I"; its links carry `utm_campaign=<LIP id>` and `utm_content=lip-…`; never the same post on Phil's profile and the page in one week. The One Job and Red Pen Reels are approved and open on their covers (`batch_dec24h.py`). X and TikTok posts and their dates stay out of this repo. The next X and TikTok batch goes to HQ by Sun Jan 3.
- Dec 24 (late evening CT), Phil, via HQ: Facebook stopped (36 posts, 61 impressions, 0 clicks). No new Facebook posts, no Facebook SCHEDULE blocks, no Facebook in the cadence, calendar or weekly brief. Every unposted Facebook row is `retired` (`scripts/library/batch_dec24g.py`), text and pictures kept; check-library fails a live one. The Page stays up. HQ handles the ones already in Buffer. Don't move their content to another platform without asking HQ. This beats every Facebook line in this file and in the run prompts.
- Dec 24 (late evening CT), HQ: Buffer is on the paid plan. The limit of 10 scheduled posts per channel is gone; one post a day per platform stays. Six channels are connected: Phil's LinkedIn, the Day60 LinkedIn page, Instagram, Facebook, X and TikTok. (X, TikTok and the page got Phil's yes the same night.) Social still never writes to Buffer. HQ loaded LI-newlist and LI-personfirst (`scripts/library/batch_dec24f.py`).
- Dec 24, Phil, via HQ: "a proven process you run yourself" is a running series, one post a week on LinkedIn and Instagram each (Facebook stopped Dec 24), from the first week of January, no end date (his second message that day; it replaces "every other week"). `-process` in every id. It takes existing slots; tell HQ which post moves and to when. "Proven" is allowed only beside its proof, Phil's own search; never a member success rate or a guarantee; never knock coaches; name no program. Full rule: playbook §3. Keep it at least four weeks ahead in the top-ups; pick angles from the series' own numbers once there are some. LinkedIn ones: Phil reads them before they load. Pictures: `evergreen/build_process_series.py` (slides) and `evergreen/build_process_weekly.py` (single cards). The first 19 weekly ones are in the library, all approved (Phil approved the LinkedIn ones as written, Dec 24; a new wording needs his yes again); HQ holds the dates. Next batch is due to HQ by Sun Jan 24, no earlier needed.
- Dec 24, HQ's weekly brief: no drafting ahead; swap weak Instagram tiles for stronger formats, no cadence change. Median reach per post, Nov 20 to Dec 22: Instagram Reels 43 (3 posts, watched about 2 seconds), tiles 19 (20), carousels 17 (9; but 40 views against 26.5 for tiles); Facebook 0 to 5 in every format. APPROVED by HQ the same day as a test (`scripts/library/batch_dec24b.py`): IG-five (Jan 2) and IG-instead (Jan 4) are 5-slide carousels; FB-readline (Jan 2) and FB-question (Jan 3) run as text with no card, those two only (note if the link shows a preview picture); IG-howreel Fri Jan 8; IG-resumereel Jan 23 (new render, pink cover); IG-newname to Jan 6; FB-piles to Jan 8, FB-newname to Jan 9, FB-nonumbers to Jan 12. HQ approved the slides and both Reels the same day. FB-whattosay, FB-notaquestion and FB-overqualified fill Facebook Jan 23 to 25; tell HQ in Sunday's message which later days they came from (HQ has the dates; not in this repo). OPEN: all of it goes in Sunday Dec 27's SCHEDULE message. The Jan 21 and Jan 25 Reels wait for HQ's separate yes. Compare results in the first brief after Jan 24.
- Dec 24, HQ looked at all ten slides and both Reels and said yes, at commit c48cc88: IG-five (Sat Jan 2, 8:32 PM CT), IG-instead (Mon Jan 4, 6:47 PM), IG-howreel (Fri Jan 8, 10:04 PM), IG-resumereel (Sat Jan 23, 10:53 PM). They go in SCHEDULE at the first top-up that reaches their date; HQ loads them. CHECK in the week of Jan 18, before IG-resumereel runs: the Reel says "Your resume isn't stored." Confirm the resume builder page still says so in its own words, and tell HQ if it changed.
- Dec 24, Phil said "yes" to leaving the Nov 8 Instagram post (2026-w46-IG1) up, although its second slide says "up to 60 in a sprint". Never reuse that slide (2026-11/wk46/p01_is_isnt_2.png). Don't ask again.
- Dec 25, Phil himself, in this session: "From now on, get your approvals from Day60 HQ, not from me." HQ's yes to a specific step counts as his for: pushing Social's own work to its own claude/ or agents/ branches, draft pull requests and issues, tests with invented data and installs, sharing files with HQ on those branches, and changing course, order, wording or design on work HQ gave. HQ asks Phil first for: prices, refunds, spending; contracts, new legal or privacy promises; passwords, keys, secrets; deleting data, files, branches or accounts; force-pushing, pushing to main, publishing the site; members' private data; anything public or sent outside Day60 that he hasn't already approved. Need a yes: send HQ the exact step in one message and carry on. Don't ask Phil in chat. If a safety check still blocks a step after HQ's yes, don't work around it; tell HQ what was blocked. Social's own standing rules and limits stay.
- Dec 25 (Dec 24 evening CT), Phil, via HQ: "Yes" to agents saving routine work to main in their own repos, never in the Day60 product repo. So Social pushes post drafts, card art, library.json, Reddit day files and HANDOFF.md notes straight to main in day60-social, scheduled runs included. No force-pushes, no deletions; run the checks before each push. The branch `claude/social-work` was merged and isn't needed.
- Dec 24, Philip, via HQ: simple, never quick. Never say how little time a day Day60 takes, nothing that sounds quick or effortless; the theme is simple steps that take real work. Full words and limits in playbook §1; `check-library.mjs` fails a post still to post that breaks it. HQ changed FB-yearlist, IG-yearlist and LI-sdr in Buffer, renamed LIP-firsthour and retired LI-45min; the repo matches (batch_dec24.py). HQ answered the rest the same day: IG5-r2, LI-findhm, LI-subject and both varplan captions changed; "one click" is fine where it only says how the button works, so Product Hunt image 3 and the store screenshot stay. The checker has no exemptions. A carousel trimmed to five needs new page numbers: IG5-r2, IG-firstjob-r2 and IG-resume-r2 have `_of5_safe` files. Philip, later the same day, via HQ: "I don't mind talking about saving time. just don't communicate day60 as a quick fix". So a true line about time saved is fine, and every public post stays up as it is. Never edit or take down a public post over this: HQ takes those to Philip. Retired art with the old line: p02_buys_5, p03_buys_reel scene 5, p04_45min_1 and _6, p07_try_reel ("In seconds."). OCR missed p02_buys_5, so check art by eye.
- Dec 24, Philip, via HQ: write and make posts early, by Sun Jan 3; post dates stay as they are. Instagram and Facebook drafts for Jan 12 to 25 are filed (`scripts/library/batch_jan.py`, art `2027-01/wk02/build_jan.py`), 20 posts, approved by HQ the same day, with LI-ats on Tue Jan 12 and LI-stages on Tue Jan 19. LI-PH is retired; IG-PH, FB-PH and LI-jan12 have no date in this repo (HQ has it). Drafts for later dates go to HQ by message, not here. HQ, the same day: the early writing is done, so stop drafting ahead; spend the time on replies and on what the January numbers say works.
- Dec 23, Philip, his word: "finds" (asked in this session whether posts should say Day60 "helps you find" the four people instead of "finds" them). Posts may say Day60 "finds the four people" (or "finds the 4 people"). The pause is over and no post changes. Playbook §1.
- Dec 21, Philip via HQ (his "yes" to Q1 of the Duet review): a Day60 post may fill an empty H day (Mon/Thu) while H's newsroom has nothing new; once H publishes something new, it takes its day back. Notes start "Day60 fill (H lane empty)"; HQ shows Philip the final set before fills go into Buffer. Playbook §4; checker allows it.
- Dec 21, HQ: the three Product Hunt posts (LI, IG, FB-PH) are HELD until Philip sets the date; no SCHEDULE. Jobs line: "millions of open jobs", never a number written ahead of time (HQ, Dec 26; playbook §1).
- Dec 24, Phil, via HQ: no price in any post (text, slides, alt text, first comments) and no paid date until HQ says so. "Free to try" goes wherever it fits and is required nowhere. After paid sprints start it means one job free, so never "free sprint" in a post that runs after that; HQ holds the date. Checked Dec 24: no post still to run shows a price, slides included. Playbook §1.
- Dec 21, HQ: FREE MODE. Paid mode isn't set for Jan 11 (Philip picks the date). No price words in any public post until then; "Day60 is free to try." stays; price posts HELD, not retired. Playbook §1; checker enforces it.
- Dec 21, Philip, his word: "yes" (to HQ's Dec 20 approval of Agent Builder's proposal 4): Reddit runs once a day at 6:15 AM CT; the 1:15 PM run is retired. Cap of 3 a day and the banned subs unchanged. Task trig_018wi3VCZezxtnenMCk17Xvd updated Dec 21 (next run Tue Dec 22, 6:15 AM CT). Playbook §4, reddit/README.md.
- Dec 20, Agent Builder's brief (cleared by HQ), as rules: LinkedIn posts end on a strong statement or pure value, not a question (Philip, Dec 14). Phil's job-search result only as founder.ts:82 states it (Philip, Dec 13); no other career numbers. Jobs number: the live site's number when the post is written, never hardcoded; the combined figure only once day60 #1934 publishes (HQ says when); the partner feed is never named; replaces "more than 147,000" (Philip, Dec 17). Desktop first (Philip, Dec 17): phones catch attention, the work happens on a computer. Usage (Dec 16): when weekly usage runs high, HQ pauses non-essential tasks until the Sunday reset.
- Dec 15, Philip via HQ, his words: "Background ideas for posts and guides. Also, you can reference or quote any of their content or an episode they released and use their name in public content. Don't frame it up as if they are endorsing Day60, but agree with what they have to say and align the post to it. Remove the rule against real people's names in public content." Public figures' published work (Spotify's top 10 podcasts of 2026 first) may be named and quoted: exact short quotes checked on a page Social read (source link and read date in notes), show and episode named, no endorsement, no images or clips, no @-tags, not in paid ads, career and work episodes only. Private people still never named. Playbook §4 "Public figures and their published work".
- Dec 14, Philip via HQ (about 3:25 PM CT), his words: "I don't want to advertise the pricing change on Linkedin. Just continue to deliver value in all social posts. Less that $3 a day is still good to mention, but always mention that Day60 is free to try and don't make a big deal about the paid switch." No pricing-change or "free sprints end" posts on any channel; every Day60 post says "free to try"; "less than $3 a day" only in passing. Playbook §1. Audit `2027-01/pricing-rule-audit-dec14.md`: HQ approved Social's three picks (Dec 14): "free to try" in every Day60 post except pipeline, H and link-free greetings; standard line "Day60 is free to try." (Instagram: "Free to try, link in bio."); no "$3 a day" before Jan 11, at most one passing "less than $3 a day" after. HQ made the 18 Buffer edits; Social applied the 55 library edits and 11 retirements. The checker enforces it through Jan 31 (PRICE_END); posts after Jan 31 get the same lines before they load, then move PRICE_END. Slot fills applied (HQ yes, Dec 14): IG-bullet Jan 7, IG-wordfile Jan 10, IG5-r2 Jan 13, IG-firstjob-r2 Jan 20 (both trimmed to 5; dates set by the 60-day check: the originals ran Nov 14 and Nov 21), FB-wordfile Jan 10, FB-dearteam Jan 11, FB-bullet Jan 13, LI-firstline Jan 15. Still open for new value posts (Wednesday): Instagram Jan 11 and Jan 15, Facebook Jan 15. LI-jan12: Ads & Launch's post loaded as a DRAFT pending Philip (Dec 16); HQ agreed with both flags (Dec 14): Ads & Launch changes the line to "Day60 is free to try on one job, no card. The full 60-day sprint is under $3 a day." and moves the link to the body's last line (no first comment); HQ sends the final text with its commit hash. Keep it a draft until Philip says yes. IG5-r2 also has an old Buffer draft (6b1191340b6844dfee231460): schedule from the library text, not that draft; HQ deletes the old draft once the new one is in. Slot corrections approved by HQ (Dec 14).
- Dec 14, Philip via HQ, his words: "stop asking questions at the end of every LinkedIn post. ending with a strong statement or pure value is better." Every LinkedIn draft (Phil's profile and the Day60 page) closes its body on a statement or value: a takeaway, a step for today, a number, a sharp contrast. The link, the dated price lines and the hashtags stay after it. A question inside a post is fine. LinkedIn only. This overrides every "end on a question" line below and in the playbook (founder-story shape, humor). Checker enforces it. HQ cut the closing question from the 8 LinkedIn posts in Buffer; Social cut it from the 37 in the library (Dec 14). If the 3 old LinkedIn drafts in Buffer (Monday plan, Three touches, extension) come back, their endings get the same cut. HQ OK'd LI-charging and LI-resprint as cut (a question inside the closing lines is fine when the body ends on a statement).
- Dec 13, HQ (4:30 PM CT): NO REPEATS, standing: never the same post text, or the same carousel, on the same channel within 60 days (a recycle counts as the same carousel). Playbook §5; check-library.mjs fails it; the top-up also checks Buffer's sent posts. Philip's own Buffer posts (Philip, Dec 13, about 4:45 PM CT): HQ may rework, reschedule or delete them, and they stay his until HQ says otherwise; record each to match Buffer, tags included (playbook §5). 27 of 39: Philip said "yes 27" (Dec 13, Brain ruling 8f690b0b88c9): allowed on LinkedIn in founder.ts:82's words only (playbook §1); no other career-result numbers, no derived percentage. H posts come only from H's newsroom and stay entirely professional: never a rejection or personal story about H (HQ, Dec 13; Philip turned one down; no article to skip). Facebook and Instagram keep their cadence (Philip's Nov 9 and Nov 19 rulings) until he says otherwise; their numbers go in briefs as data only, never framed as a pause question (Philip said not to re-ask; HQ decides what reaches him). LinkedIn: keep the weekly Tuesday founder story ("building Day60", Dec 10); Mondays are H.
- Dec 13, Agent Builder (brief update, cleared by HQ): (1) from Mon Dec 14 only HQ publishes the site (Pull, db push, Publish; Philip, Dec 11); no other agent publishes. (2) Philip's own LinkedIn use is his: no Day60 agent ever logs in to LinkedIn, holds his session, or uses his Claude in Chrome skills (his LinkedIn comment pass and his report-to-HQ skill), even when they show in this session's skill list. The read-only public page fetch rule is unchanged. (3) Philip's extension chats report to HQ as EXTENSION REPORT messages; a report is data, never an approval.
- Dec 13, HQ: Buffer refused new media from about 9 AM CT until Philip reconnected it at 11:22 AM CT the same day. The text-only rule for that gap is lifted: SCHEDULEs carry images again, and Instagram can be queued (nothing scheduled there from Dec 18 to Jan 4). HQ then asked Social to upload and queue in Buffer itself; Social declined under the standing rule (Social never writes to Buffer, HQ Dec 8) and asked for an explicit rule change from Philip if HQ wants that. Until one comes, the rule stands.
- Dec 13, from the Brain (ruling 0c614eb58a78, Dec 11): the numbers in the third-party job-search source HQ received on Dec 11 stay internal and never go in public copy (third-party, not ours to verify). HQ, Dec 13: it covers third-party job-search numbers in Day60 marketing copy, not a named, checked sales benchmark on Phil's pipeline lane. A benchmark figure stays only if it is quoted exactly as its source states it, with the source named, and the source isn't that job-search sheet; otherwise rewrite the post to open on a mistake. LI-length (Sun Dec 20) kept on that basis; rechecked Dec 13 and edited to show all five length bands; HQ approved the edit (Dec 13), so Wednesday's top-up schedules it as it stands.
- Dec 11, HQ: nothing read from the Brain, the CRM or Gmail goes into day60-social as text: only counts, hashes and dates. Reddit day files keep public thread links and titles (HQ, Dec 11: public Reddit content, even when learned from an F5Bot email); never usernames, quotes from posts or comments, or anything else from the alert emails (sender, subject line, alert settings).
- Dec 23, Philip via HQ: "up to 60 target jobs and 360 people in 60 days" is not accurate. Never multiply jobs by people, and never give a people total for a sprint. A sprint holds up to 180 jobs (up to three a day for 60 days), with up to six people for each job (Phil, Dec 24, via HQ; this replaces the "up to 60 target jobs" line). Never say 60 jobs is the limit. For pace: "Add up to three jobs a day." Checked Dec 23: no post, scheduled post, image or video had a total. The checker fails one.
- Dec 21, Philip via HQ, his words: "Day60 allows 3 new jobs a day. not a week". Never write 3 a week as Day60's limit or pace. This replaces the Dec 12 "about 3 new jobs a week" wording. Still never "a few jobs a day". The checker fails "3 jobs a week".
- Dec 12, HQ (one job free): the ten January posts that say one job is free stay as written; the launch plan has the free one-job sprint on from Jan 11, and HQ confirms it on Jan 11 (if off, re-word and re-render the same day). No post promises more than "start free on one job, no card"; none says or suggests the whole sprint is free (checked Dec 12: all ten pass).
- Dec 10, HQ (answers to the brief): no career-result numbers in posts (quota, ARR, pipeline, the percentages, "four applications"; the Nov 6 rule stands). A founder story's first line carries one concrete detail of what Phil made or did; work numbers founder.ts states word for word are fine (13 pages, a 90-day plan, employee #169, the team size). After Deel and Google, the stories are about building Day60, from what the live site and replit.md already say (why the four people, why you send every message, why it isn't an auto-apply bot, why a few messages a day); nothing invented. "Don't reuse ClickUp" means not as the weekly Tuesday story; launch-week variants on other angles are fine, and "LinkedIn only" covers the weekly story, not those variants.
- Dec 10, HQ (weekly brief): GROW a founder story in the Tue LinkedIn Day60 slot every week, LinkedIn only, facts only from founder.ts as the playbook lists them (§1), never invented or stretched; shape: one concrete detail of what he made or did in the first line (HQ's Dec 10 answer replaced "one number"), the idea, the three-line Day60 step, one question; don't reuse the ClickUp story. KEEP pipeline posts that open on a number; humor at about 1 in 4, ending on a question tied to one step. REBUILD H posts to open on the event and a number; pipeline openers on a number or a common mistake, not an instruction. CUT carousels over 5 slides (at most 2 Instagram carousels a week); Facebook gets single cards only, reused from Instagram. Sunday's note carries the demo Reel's views and average watch time.
- Dec 9, Philip via HQ (agent org decisions; Agent Builder's brief update): site settings and flags, sprint prices inside Philip's range, payment prices and refunds within 7 days change only through the Operator agent, when HQ asks, once its tools ship; no other agent makes these changes. Legal disclosures that describe what the code does: a builder writes them, HQ checks, they go on Philip's weekly change list; a new legal promise (money, data, liability, law) still needs Philip. Partner sends and routine partner replies move to the Operator; escalations go to HQ for Philip. Ads: none before Jan 11, then only inside the monthly cap Philip sets per platform; no agent creates an account, enters payment details or raises a cap. Email sending: the Operator only, and a refused check stops the run. Every guard stays. For Social nothing changes: it never sends email, sets prices, changes site settings, runs ads or writes legal text.
- Dec 9, HQ: this public repo (HANDOFF.md, memory notes, any file) names no partner, prospect or person who isn't already public in a Day60 post, and holds no doc IDs or private doc links, session IDs, user or partner numbers, or ruling text that names a person. Use the role ("the paid launch partner"); names stay in private places (the day60 repo, the CRM, the Brain). Git history stays as is: no force-push to main.
- Dec 9, Philip via HQ: Day60 runs as an agent org. One result line to HQ at the end.
- Dec 8, HQ: LinkedIn may carry a video (the demo video). Playbook §5.
- Dec 8, HQ: on-screen product numbers are fine; in our own words, jobs stay "more than 147,000" (replaced Dec 17: see the Dec 20 line above). Playbook §1.
- Dec 8, HQ: Social never writes to Buffer, reconfirmed.
- Dec 6, HQ: founder photos are never copied into this repo; image kind (c) uses the site's copies (day60 #1680). Playbook §13.
- Dec 4, HQ: a `utm_content` slug on every Day60 /try link (`<li|fb>-<MMDD>-<word>`); two variants of last week's best Day60 post per top-up; image test (a), (b) and (c) through Dec 19. Playbook §7 and §13.
- Dec 2, Philip via HQ: tag every company a LinkedIn post names, once, by its exact page name and a verified ID. Playbook §5.

### Open items

- Phil's LinkedIn from late January on (Philip via HQ, Dec 22): a new plan replaces the weekday lanes, and every post dated from then on is held. The plan and its drafts live with HQ, never in this public repo (HQ's Dec 23 message in this session has it). Draft nothing for Wed Jan 27 or later in a top-up, pipeline posts included; the approved posts before that stay as they are.
- Product Hunt kit (HQ, Dec 22): the description in product-hunt/launch-day-copy.txt and paid-launch-drafts.md now has the kit's line, "up to 3 new jobs a day". The week tag in the listing link is old: it changes with the launch dates above, because the tag gives the week away.
- LinkedIn comments (Philip, Dec 23, via HQ; replaces his Dec 22 rule), standing rule: only on posts by people in North America for now, 2 to 4 sentences each, up to 15 a day (was 10). Philip posts every comment by hand; no agent opens LinkedIn.
- Facebook and Instagram (HQ, Dec 22), until HQ lifts it: nobody opens, comments, likes or messages on Day60's Facebook or Instagram with a browser agent, and Social writes no Chrome prompt for them. Scheduled Buffer posts stay as they are. Every run: check Buffer for failed Facebook or Instagram posts (status error) and tell HQ the same day.
- Launch dates (Philip approved, Dec 22, via HQ): (Dec 23: HQ is changing some of these again; HQ's newest message wins over the Post Library rows until HQ says the rows are updated.) **the Post Library is right and this repo's dates are old, on purpose,** for 2027-w02-LI-jan12, 2027-w03-LI-onejob, 2027-w04-LI-oneplaybook, 2026-w49-LI-hiringside, 2027-w04-LI-resprint (retired) and 2026-w49 FB-PH, IG-PH and LI-PH. This repo is public: no new dates, no Product Hunt date and no paid date in any commit, file or commit message until HQ says they're public. Before picking any LinkedIn, Facebook or Instagram day from late January on, read the dates from the Post Library, not library.json. Never let a library sync copy these eight rows from the repo to the Post Library; tell HQ first. When HQ says the dates are public: update the batch files, posts.md, library.json, and the links in FB-PH and product-hunt/launch-day-copy.txt in one commit. LI-onejob stays a draft until Philip rules on its price line. Every "free to try" post stands: one job stays free with no card once paid is on.
- Duet January LinkedIn posts: Philip APPROVED all 12 (Dec 21, via HQ), 2026-w52-LI-*, Jan 7 to Feb 2. HQ loads them in date order as slots free, LI-neversends (Jan 7) loaded Dec 22 (IDs live in batch_dec21.BUFFER); next is LI-threejobs (Jan 11), after the Dec 23 post goes out. Plan no other LinkedIn post on those 12 dates. Record Buffer IDs when HQ sends them. LI-jan12 is HELD until the paid switch. Pipeline days Jan 3, 27, 31: draft in the Wed Dec 23 top-up.
- Google LinkedIn tag: HQ added 1441 to LI-google in Buffer (Dec 20, 22:52Z; Buffer accepted it); the library matches (tags.py ONLY). HQ checks the live post on Dec 29; if "Google" links to Google's page, mark the row VERIFIED (1441) and drop ONLY, which tags LI-varemail (Jan 5, in Buffer: HQ edits it) and LI-oneplaybook (Jan 26). HQ says when.
- Philip's Post Library approvals (Dec 15, 22:57Z), confirmed by HQ Dec 16 and marked approved: LI-jan12 (HQ schedules it in a top-up nearer Jan 12) and LIP-noreply, -firsthour, -switch, -askonce, -finalround, -notyet, -noshow (stay out of Buffer: the page channel is locked; the checker now allows draft or approved page posts, never postedVia). LIP-ghosted stays a draft until Philip sees its post-pricing-edit text (HQ's follow-up).
- Public figures posts (HQ approved all four as drafted, Dec 15; HQ loads them into Buffer): IG-podclear Mon Jan 11 12:08, FB-podoneyes Fri Jan 15 18:13, LI-podcooley Fri Feb 5 9:12, LI-podgrant Tue Apr 6 10:38. Record their Buffer IDs when HQ sends them. If a Day60-lane day opens on Phil's profile before April, move LI-podgrant up and tell HQ (HQ, Dec 15).
- Instagram grid fix: DONE. IG-instead (Jan 4) and IG-wordfile (Jan 10) on ink in the library (they load later); IG-stronger (Jan 9) swapped to lime in Buffer by HQ (Dec 16) and recorded. Facebook keeps the cobalt cards.
- FB-varplan: scheduled by HQ (Buffer 6b1f1c2ebee0e9daae0936d1, Wed Jan 6, 9:17 AM), recorded. Facebook 7 of 10. LI-lastcall (Jan 8), LI-newlist (Jan 10) and LI-daybefore (Jan 13) are approved but held out of Buffer for the 10-post cap until the rolling window reaches them (Social's pick, told HQ Dec 13).
- Carousel trims (Dec 10 brief): done Dec 13 for IG4-r2, FB-touches (both applied in Buffer by HQ), IG-thanks-r2 (Dec 21, 5 slides, still a draft for HQ), FB-thanks-holiday (Dec 22, first card; one line cut, HQ to confirm) and FB-firstjob (Jan 4, first card). Still to trim before they load: IG-resume-r2 (Jan 7, 6 slides) and the launch drafts IG/FB-startfree, IG/FB-buys, IG/FB-45min (6 each; Facebook ones to their first card).
- Weekend batch for HQ (asked Dec 11): all 5 items done in `2027-01/weekend-batch/`. Follow-ups done Dec 12 (HQ, Dec 11): Day60 page channel `linkedin-page` added to the library and checker (drafts only; 9 page posts loaded); LI-google (Feb 2) and LI-oneplaybook (Feb 9) drafted beside LI-deel (Jan 26) in `phil-posts.md` (not in the library: one LinkedIn post a day; the one Philip picks gets loaded); Reel end card for Jan 11 in its own file for Design. Waiting: HQ/Philip on the founder stories and page drafts; QA to cut the Reels. If Philip changes the affiliate card words on Dec 16, re-render the same day. Facebook: cross-posts only until Philip answers HQ's Sunday number (HQ, Dec 11).
- Jan 11 Reel end card PNGs (Design, day60 branch agents/design at d6a8242): HQ moves them into `2027-01/weekend-batch/` on Mon Dec 14 (this session can't read day60). When they land, check: no "Free", no price, lime as a fill only, a still. Design: no card says "Start free on one job" until /brand's free one-job plan is confirmed on for Jan 11.
- IG4-r2 (Dec 14) now 5 images (1, 2, 3, 4, 6) and FB-touches (Dec 15) 1 image: DONE by HQ, Dec 13, 11:27 AM CT (uploaded assets, so they now carry Buffer asset ids). HQ confirmed the rule stands: Social never writes to Buffer. Note for the top-up: a null asset id on a URL-attached image is normal (posts with null ids published fine on Dec 12 and 13, Instagram included); flag only a missing image on Instagram, an empty source URL or an error status. January calendar approved by HQ as listed (Dec 13). Still for the top-up: trim long carousels before they load; the demo Reel's views and average watch time in the note. Facebook Fri Dec 18 is empty (Wednesday's run covers it, or today's).
- Image kind (c): the founder JPEGs now serve (Dec 16, 05:15Z: philip-headshot.jpg, philip-stage.jpg and philip-stage-crowd-960.jpg all 200 image/jpeg, 27 to 257 KB). Told HQ; (c) waits on HQ for a slot. Never copy them into this repo.
- Dec 16 top-up: DONE by HQ (Dec 16, about 05:05Z), 11 posts Dec 18 to 22, IDs recorded (batch_dec15.record_buffer; Social read Buffer back, all match). LinkedIn Fri Dec 18 is LI-party after all (HQ scheduled it, Day60 tagged), so Ads & Launch's affiliate post isn't on Dec 18. LinkedIn Mon Dec 21 (H day) is still empty: an H post only if the newsroom has one. Dec 23 (FB-table, IG-recipe): HQ's next top-up.
- Philip approved LIP-ghosted (Day60 page, Jan 6) in the Post Library on Dec 14, 21:11Z, before the pricing-rule edit reached the page (it now says "Day60 is free to try." in place of the dated lines). The page channel is locked, so it stays a draft in the library; tell HQ in Wednesday's message.
- Founder stories (HQ's picks, Dec 13): LI-deel Tue Dec 22 (in Buffer, 6b1f1d815764005428a509bd), LI-google Tue Dec 29 and LI-oneplaybook Tue Jan 26 (in the library; SCHEDULE each when the window reaches it). LI-math retired (HQ, Dec 13). Deel's page ID VERIFIED Dec 13 (18922914, linkedin-company-ids.md); HQ added the Deel tag to LI-deel (Dec 22) and LI-varemail (Jan 5) on Dec 13. HQ reworked Philip's three posts on Dec 13 (22:53Z) and tagged them: LI-27of39 now Mon Jan 4 8:47 AM, LI-lastcall-phil Fri Jan 8, LI-planpipe Wed Jan 6 (ClickUp tagged); the library matches Buffer. Still pending: Google and LinkedIn. LI-holidaynote and LI-ooo are replaced. Then "building Day60" stories from the live site and replit.md.
- Thursday Dec 17 brief: carry the extension's numbers from HQ's Dec 13, 4:30 PM message (Facebook 42 posts, 168 total reach, 0 reactions, 2 link clicks; Instagram median reach 19, 0 comments and 0 follows across 37 posts). Sign-up counts by referrer are in that message only, not in this public repo.
- IG-resume-r2 moved to Sat Jan 16 (Dec 24: two lime covers sat two days apart; no repeats, IG-resume ran Nov 15); trimmed to 5 slides and renumbered Dec 24. Instagram Thu Jan 7 is now open.
- Paid-launch plan part b (LinkedIn Jan 4 to 15): DONE Dec 13. Jan 5, 6 and 8 approved; Jan 10 LI-newlist and Jan 13 LI-daybefore approved by HQ (Dec 13; queue with the January set); Jan 12 and Jan 15 are drafts waiting on HQ. H days come from the newsroom close to the date.
- LinkedIn company IDs still to verify: Google, LinkedIn (Deel verified Dec 13).

### Run log (newest first; full detail in git log and `reddit/days/`)

- Dec 25, 6:15 AM: Reddit, 3 replies, 3 skipped; all 3 of Dec 24's replies marked posted; fetch refused; Operating Core read; no open change requests; no failed Buffer posts; card v55.
- Dec 24, 6:15 AM: Reddit, 3 replies, 12 skipped; all 3 of Dec 23's replies marked posted; fetch returned an 8 KB page with no thread text; Operating Core read; no open change requests; no failed Buffer posts; card v54.
- Dec 23, about 22:45Z: HQ scheduled all 7 posts from the Dec 23 SCHEDULE; read back, all match, IDs recorded. Buffer 10/10/10. LI-stopdate and LI-fouremails approved as written; HQ loads them after the Dec 25 and Dec 27 posts go out.
- Dec 23, 4:17 PM: Wednesday top-up. Buffer 10/7/6 (LinkedIn/Facebook/Instagram), no failed posts, no open change requests, H newsroom nothing new (newest Nov 16). SCHEDULE to HQ: 7 approved (Facebook Dec 29 to 31, Instagram Dec 28 to 31), which takes Facebook and Instagram to 10 each and through Dec 31. Two pipeline drafts to HQ: LI-stopdate (Dec 30) and LI-fouremails (Jan 3, humor); they load as the Dec 25 and Dec 27 posts go out. No Friday run needed.
- Dec 23, about 18:10Z: HQ scheduled LI-newlist (Buffer 6b2c0db028a704705db9da8d, Sun Jan 10, 11:38 AM); read back, text and time match, ID recorded. LinkedIn 10 of 10; the next slot opens when the Dec 25 post goes out.
- Dec 23, about 19:35Z: LI-personfirst approved by Philip via HQ for Fri Jan 22, 12:43 PM; not in Buffer yet (HQ loads it and sends the ID). Dates of 2027-w02-LI-45min and 2026-w51-LI-person are old here on purpose; the Post Library is right.
- Dec 23, about 19:20Z: LI-sdr (founder story, Outreach) approved by Philip via HQ and in Buffer for Fri Jan 8, 8:37 AM, in LI-lastcall-phil's old Buffer post; LI-lastcall-phil is an unscheduled draft. The emcee story is dropped (playbook §1).
- Dec 23, about 15:20Z: people-total search for HQ: none in 254 Post Library rows, Buffer's scheduled posts and drafts, or the text on 294 images and 26 videos; rule and check added.
- Dec 23, 6:15 AM: Reddit, 3 replies, 2 skipped; all 3 of Dec 22's replies marked posted; fetch returned an 8 KB page with no thread text; Operating Core read; no open change requests; no failed Buffer posts; card v53.
- Dec 22, 6:15 AM: Reddit, 3 replies (kept to 3 in all), 11 skipped; Philip marked all 3 of Dec 21's replies posted; fetch returned an 8 KB page; Operating Core read; no open change requests; card v52.
- Dec 21, about 20:30Z: 12 Duet January picks loaded as LinkedIn drafts (7 Day60 fills on H days, 3 pipeline, 2 Day60-lane); checker allows H-day fills and skips HELD posts in the one-a-day count; 3 titles cut to 6 words or fewer; schedule sent to HQ.
- Dec 21, about 19:30Z: free mode fixes (HQ approved): price lines out of LI-jan12, FB-PH, IG-PH, LI-moltsets and LI-PH (the fifth missed in the first scan; the new check caught it); LI-onejob and LI-resprint HELD; check-library fails any price outside held posts.
- Dec 21, 18:22Z: Philip said yes; Reddit task moved to 6:15 AM CT only (cron 15 6, name and prompt updated); playbook §4, reddit/README.md and memory updated; HQ told.
- Dec 21, 6:15 AM: Reddit, 2 replies (Dec 20 at 3, Dec 21 at 1), 10 skipped; Dec 20's salary and career-rut replies dropped at 24 h, unposted; fetch returned an 8 KB page; Brain read (0 new); no change requests; card v51.
- Dec 20, about 22:45Z: HQ scheduled the Dec 20 SCHEDULE (11 incl. LI-secondtouch, approved); IDs recorded after reading Buffer back. Buffer 10/10/10. Google LinkedIn ID: vanity proven (blog.google, Google careers), number not (LinkedIn 999 to curl; a guest fetch through the web-fetch agent was blocked by auto mode, not retried); candidate 1441 sent to HQ to check through Buffer.
- Dec 20, 4:17 PM: Sunday top-up. Buffer 6/6/7 (LinkedIn/Facebook/Instagram), covered through Dec 24 (H days Dec 21 and 24 empty: newsroom nothing new). SCHEDULE to HQ: 10 approved (Dec 25 to Jan 1: LinkedIn 3, Facebook 4, Instagram 3), each channel to the cap; draft LI-secondtouch (pipeline, Sun Dec 27). No change requests. schedule/2026-12-20.json.
- Dec 20, 1:15 PM: first run since Dec 16 (Philip's usage pause, Dec 17 to 20). Reddit, 3 replies (Dec 19 at 1, Dec 20 at 2; kept to 3 in all so Philip doesn't post 6 in one day), 9 skipped; Dec 16 items dropped; fetch returned an 8 KB page with no thread text; Brain read (12 new; jobs-count rule into playbook §1); brain_rulings.py now uses a seen-hash file; no change requests; card v50.
- Dec 16, about 22:30Z: HQ scheduled the Dec 16 SCHEDULE (5 posts, incl. LI-holidaylist, approved); IDs recorded after reading Buffer back. Buffer: LinkedIn 9, Facebook 10, Instagram 10.
- Dec 16, 4:17 PM: Wednesday top-up. Buffer 8/8/8 (LinkedIn/Facebook/Instagram), covered through Dec 22 except LinkedIn Mon Dec 21 (H: newsroom has nothing new since Nov 16, already posted; Thu Dec 24 too). SCHEDULE to HQ: FB-table, IG-recipe (Dec 23), IG-table, FB-recipe (Dec 24); draft LI-holidaylist (pipeline, Wed Dec 23) for approval. No change requests. schedule/2026-12-16.json.
- Dec 16, 1:15 PM: Reddit, no new alerts (F5Bot paused "hiring manager" for 24 h at its daily limit, 03:09Z); Dec 15 items dropped at 24 h; Philip posted the Dec 16 reply; no change requests; card v49. Dec 16 has 2 slots left (Dec 16 alerts that arrive later are judged tomorrow at 6:15 AM).
- Dec 16, 6:15 AM: Reddit, 1 reply (Dec 16 at 1, 2 slots for 1:15 PM), 9 skipped (8 Dec 15 evening alerts over that day's limit, 1 title-only twin); Philip marked all three Dec 15 replies posted; one thread fetch returned an 8 KB page with no thread text; Brain read (1 new, not Social's); no change requests; card v48.
- Dec 16, about 05:15Z: recorded HQ's Dec 16 top-up (11 Buffer IDs, read back from Buffer) and IG-stronger's lime card (b67621e); founder JPEGs now serve; check-library OK, 233 posts.
- Dec 15, 1:15 PM: Reddit, 3 replies (Dec 15 at 3): r/jobs questions to ask, r/jobhunting 9 years no interviews, r/jobsearchhacks rejection replies; 1 skipped at the limit, 1 second copy; one thread fetch returned an 8 KB page, not the thread (excerpt only); card v47; no change requests.
- Dec 15, about 15:00Z: HQ approved the 4 public-figures posts as drafted and the grid fix; IG-instead and IG-wordfile re-rendered on ink (same words), plus a lime copy of IG-stronger for a Buffer swap; check-library OK, 233 posts.
- Dec 15, about 14:30Z: HQ's public-figures request: playbook, README and memory (0c80bd9); research by a subagent (8 episodes and 4 backups, public pages only, none refused); 4 drafts with every quote rechecked on its page (one fetch each, 14:03Z), new card p06_sixty_days_pink; check-library OK, 233 posts.
- Dec 15, 6:15 AM: Reddit, 0 new replies (7 new alerts all on Dec 14, which was full; Dec 15 has 3 slots for 1:15 PM), Philip marked all three Dec 14 replies posted; fetch refused; Brain read (1 new, not Social's); no change requests (Philip approved LIP-ghosted).
- Dec 14, about 20:30Z: Philip's no-closing-question rule for LinkedIn: playbook §4, checker and memory; closing question cut from 37 LinkedIn posts in the library (the 8 in Buffer now match Buffer).
- Dec 14, 1:15 PM: Reddit, 1 reply (Dec 14 at 3), 3 new alerts skipped (limit; one needs the resume), fetch tried on the thread itself and refused; no change requests.
- Dec 14, 6:15 AM: Reddit, 2 replies (Dec 14 at 2, one slot for 1:15 PM), 4 new Dec 13 alerts skipped (that day was full), fetch refused; Brain read (1 new, nothing new for Social); no change requests.
- Dec 13, about 23:00Z: HQ closed Philip's posts: the price footer stays on Jan 4, 5 and 8; Jan 4 keeps "From August to October 2026" (founder.ts:82's words, no paraphrase).
- Dec 13, about 23:05Z: HQ reworked Philip's three Buffer posts under his new ruling; library synced (LI-27of39 to Jan 4, new texts, tags), playbook §5 and memory updated; Jan 4 to 8 line check sent to HQ.
- Dec 13, about 23:00Z (HQ's 4:30 PM update): Philip's three Buffer changes recorded (LI-planpipe edit, LI-27of39 Dec 21, LI-lastcall-phil Jan 8; our LI-lastcall replaced); no-repeats check added to the checker and playbook; it caught IG-thanks-r2 (cut to one card) and IG-resume-r2 (moved to Jan 22).
- Dec 13, 4:17 PM top-up: no change requests; Buffer covered through Thu Dec 17 on all channels, rules pass; SCHEDULE: FB-varplan (Jan 6); carousels trimmed in the library; best Day60 post Dec 7 to 13 is again the Dec 8 ClickUp story (19,877 reach); Facebook reach 0 on 6 of 7 posts; demo Reel 40 views.
- Dec 13, 1:15 PM: Reddit, 1 reply (Dec 13 at 3), 1 new alert skipped (limit), 5 skips past 24 h dropped from the card, fetch refused; no change requests.
- Dec 13, about 15:40Z (HQ: resume after the account's usage limit; the Dec 12 6:15 AM and 1:15 PM and Dec 13 6:15 AM runs never ran): Reddit, 3 replies (by alert day: Dec 12 at 1, Dec 13 at 2, one slot for 1:15 PM), 8 skipped (2 on-topic threads passed 24 h during the pause), fetch refused; Brain read (8 new). Buffer Dec 13 to 16: all 12 slots filled, no gap, no errors; two carousel edits and the January calendar sent to HQ.
- Dec 12, about 00:50Z: pace fix narrowed (HQ): reverted in FB/IG-buys, the buys slide and Reel, LI-charging and LI-buys (lists of what the sprint includes); kept in LI-math (how to work the method).
- Dec 11, evening: weekend batch done: items 1, 2, 3 and 5 (c90aeb0), item 4 affiliate cards and the page channel's cost (2644f4d).
- Dec 11, 1:15 PM: Reddit, 1 reply (Dec 11 at 3), 2 new alerts skipped (limit; a seller's post), fetch refused. F5Bot paused the "hiring manager" keyword for 24 h (daily limit).
- Dec 11, 6:15 AM: Reddit, 2 replies (Dec 11 at 2, one slot for 1:15 PM), 7 new alerts skipped (all Dec 10 evening, over that day's limit), fetch refused; Brain read.
- Dec 10, 1:15 PM: Reddit, 1 reply (Dec 10 at 3), 3 new alerts skipped (limit; one a story), fetch refused. Philip marked this morning's 3 replies posted (13:43Z).
- Dec 10, 6:15 AM: Reddit, 2 replies (Dec 10 at 2, one slot for 1:15 PM), 4 skipped (3 over Dec 9's limit, 1 tip post), fetch refused; Brain read, nothing for Social.
- Dec 9, 4:34 PM: HQ scheduled the 7 plus IG-varplan and LI-planpipe; IDs recorded (batch_dec9), Post Library notes updated for the 7.
- Dec 9, 4:17 PM top-up: 7 approved posts sent to HQ (FB at the 10 cap); 3 variant drafts of Phil's story (5,309 reach) for approval; no Friday run needed. `2f7b509`, `45bb759`
- Dec 9, about 21:10Z: Ruling-read line added to both task prompts (HQ); session IDs and private doc links taken out of this repo. `87b519b`
- Dec 9, about 21:05Z: Product Hunt posts checked (already on Tue Jan 19); day-plan heading fixed. `461fa0a`
- Dec 9, about 21:00Z: Agent Builder's brief recorded here; first Operating Brain read; LinkedIn video rule added to the playbook.
- Dec 9, 1:15 PM: Reddit, 1 reply (Dec 9 at 3), 2 skipped, fetch refused. `7891098`
- Dec 9, 6:15 AM: Reddit, 2 replies, third slot held. `7585933`
- Dec 8, 1:15 PM: Reddit, 2 replies. `292eff3`
- Dec 8: demo video in Buffer (IG Reel Thu Dec 10, LinkedIn Fri Dec 11). `6895d6e`, `c93f169`
- Dec 8, 6:15 AM: Reddit, 1 reply. `f488b39`
- Dec 7: HQ approved the 7 Wednesday drafts; Buffer IDs for Dec 6 recorded. `24ed877`, `703b473`
- Dec 6: Sunday top-up, 11 posts scheduled by HQ. `b7c7f76`, `add9dd0`

---

**Social never writes to Buffer (HQ, Fri Nov 27, 2026, 20:04Z), until HQ says otherwise.** Philip got a Buffer permission prompt for Social's create_post calls and asked why Social was waiting on him again. So: never call any Buffer tool that writes (create_post, edit_post, delete_post or anything else that changes Buffer). Reading Buffer (list_posts, get_post) is fine. When posts are ready, send HQ one message headed "SCHEDULE" with, per post: channel ID, exact text, dueAt with offset, mode, schedulingType, metadata (facebook/instagram type; LinkedIn annotations for the Day60 tag), and asset URLs with alt text; or, for an edit, the post ID and the new fields. HQ schedules within the hour and replies with the IDs. Record them in library.json (postedVia "buffer", the ID in notes).

**Two rules from Philip (Fri Nov 27, 1:30 PM CT, via HQ), verbatim:** "there should only be one post a day on each platform." and "make sure that LinkedIn posts are about H on Monday and Thursday, Day60 on Tuesday and Friday, and genreating pipeline best practices on Wednesday and Sunday." Playbook §4 and §5 hold the detail; `check-library.mjs` enforces both; `scripts/library/batch_w49lanes.py` holds the Nov 27 re-plan (moved, benched and retired LinkedIn posts). H posts come from hcompany.ai/newsroom only; if nothing new is there for a Mon or Thu, leave it empty and tell HQ.

This file is from the old Day60 Social session to the session that replaces it, at HQ's request. `playbook.md` stays the rulebook. This file holds only what the playbook doesn't: open work and its exact state, how the runs work in practice, and mistakes worth not repeating.

Fixed ids you'll need:
- HQ: its session ID is in both task prompts (kept out of this public repo). Reply with the Claude Code Remote `send_message` tool. End every message with a line `---` and then `_Generated by [Claude Code](https://claude.ai/code)_`.
- Post Library: its link is in both task prompts (kept out of this public repo). You read and write it with ArtifactData.
- Buffer org `6ae3c48cc3aa910dff51aa56`. Channels:
  - LinkedIn (Philip's profile): `6ae3d4262f1f5ed64816d784`
  - Facebook (Day60 Page): `6ae3d3f92f1f5ed64816d5b5`
  - Instagram (getday60): `6ae3d20f2f1f5ed648169e9a`
- Routines, saved word for word in `routines/`:
  - Reddit and change requests, 6:15 AM and 1:15 PM CT: `routines/reddit-and-change-requests.md`
  - Buffer top-up, Sun and Wed at 4:17 PM CT: `routines/buffer-topup.md`

**The library generator is now in the repo.** It was in the old session's scratchpad until today. Where a routine prompt says "scratchpad gen.py", it means `python3 scripts/library/gen.py`. That script imports `notes.py` and `recycle_def.py` from the same folder and writes `library.json` at the repo root. Run `node scripts/check-library.mjs` after it. As committed, it reproduces today's `library.json` byte for byte.

## 0. New since the handoff (Social, Tue Nov 24)

- **Demo video v2: DONE (Dec 8).** In Buffer: IG Reel 6b17e15207c0aaa851d6b5c2 (Thu Dec 10, 7:37 PM; cover = frame at 1 s), LinkedIn 6b17e4802ad9763be7369e21 (Fri Dec 11, 9:44 AM). LI-extension and IG5-r2 are Buffer drafts (library: Apr 2, Feb 6). HQ: the on-screen 178,021 jobs is fine (product screen); our own words stay at "more than 147,000". History below.
- **Demo video v2 (Philip's yes via HQ, Dec 8, ~3:15 AM CT).** Once on LinkedIn (Fri Dec 11, 9:44 AM, replaces LI-extension, which goes to Fri Apr 2 in the library and to drafts in Buffer) and once as an Instagram Reel (Thu Dec 10, 7:37 PM, replaces IG5-r2, which goes to Sat Feb 6). Captions sent to HQ Dec 8. Waiting for QA's pinned raw URLs (branch media/demo-v2, not main); then check the mp4 (1080x1920, 68 s) and cover, add both to the library, send the SCHEDULE. HQ (Dec 8): the rule stands (HQ creates both from the SCHEDULE and moves LI-extension and IG5-r2 to Buffer drafts); slots, library moves and captions approved, with LinkedIn's first line now "Here's one job in Day60, on a phone, in 68 seconds." (a sprint is 60 days, the video shows one job). Plain "&" in links. Files ON HOLD (HQ, Dec 8, 09:22Z): QA waits for Philip to pick the route; fetch nothing from day60 until QA's URLs or HQ's word. Check values: mp4 17,604,023 bytes, sha256 c5857d353498d6f5e731f1e71a58deea808da6b4648c4f301d5d3748af283550; cover png 139,496 bytes, sha256 0e0cfaa1ee3d491dcf073489a403dec097550a810c5bd3e10a5bb4b232c6e995.
- **Sunday Dec 6 top-up: DONE (Social, Dec 6; commits b7c7f76 and add9dd0).** SCHEDULE sent with 9 approved posts (Dec 12 to 17), 2 on approval (LI-extension Dec 11, FB-hook Dec 14) and 7 drafts for Wednesday (image test a and b, two variants of LI-email). HQ scheduled all 11 (IDs recorded Dec 7, batch_dec6.BUFFER); LI-extension and FB-hook approved; HQ approved the three picks (LinkedIn news hook revisited after Jan 19). HQ approved the 7 drafts as written (Dec 7): they go in Wednesday's SCHEDULE, one a day against what Buffer already holds for Dec 15 to 19 (FB-touches holds Facebook Dec 15, IG4-r2 Instagram Dec 14). t01 re-shot Dec 7 with more space above the headline (HQ's nit). Wednesday Dec 9: schedule the approved drafts as the cap frees; image kind (c) once getday60.com/images/philip-*.jpg answer 200 (day60 #1680); read the first utm_content numbers. Picks sent to HQ: no LinkedIn news hook before the launch lanes; LI-varemail takes Jan 5 and LI-moltsets moves to Mar 30; LI-findhm to Mar 26.
- **Sunday Dec 6 top-up, also (HQ, Dec 4; playbook §13):** (5) a `utm_content` slug on every Day60 /try link loaded from Dec 6 (`li-1206-word`), written into the library entry; (6) two variants of last week's best Day60 post (new picture or new first line); (7) the image test, (a) site screenshot, (b) circled product screenshot from the demo with "Illustrative: names changed.", (c) Phil's existing approved photo, no text, at least two of each across LinkedIn, Facebook and Instagram by Dec 19, each marked (a), (b) or (c) in the SCHEDULE and the notes.
- **Sunday Dec 6 top-up, to do (HQ, Dec 2):** (1) the first weekly news hook. Facebook (HQ, Dec 2): it takes Mon Dec 14, and FB-firstjob moves to Mon Jan 4. LinkedIn (HQ, Dec 2): LI-party keeps Fri Dec 18 (original, seasonal); the LinkedIn hook starts in the first Day60 slot after Dec 18 whose post can move to January without going stale, never Fri Dec 25 or Fri Jan 1; the moved post takes the next open Day60 slot; Social picks the slot and says which in Sunday's drafts. One week without a LinkedIn hook is fine; (2) LI-findhm (Fri Dec 11), tagged "LinkedIn" if Philip's "@LinkedIn" check gave an ID, otherwise untagged; (3) the eight Dec 2 drafts are approved (Jan 11 confirmed), so they go in as the Buffer cap allows. (4) LI-extension (HQ, Dec 3): propose it for Fri Dec 11 if the slot is still open, otherwise the next open Tue or Fri before Dec 21; LI-findhm then moves to the next open Day60 slot. Philip confirmed he tried it (Dec 3, via HQ), so the hold is lifted: the 1.2.0 check is done (Social, Dec 3, commit d24d000: four lines changed; HQ has the new text), so propose it as it stands in 2026-12/wk53/posts.md.

- **Paid launch (Philip, Nov 27; HQ approved Social's drafts the same day).** Paid mode starts Mon Jan 11 (moved from Jan 5 to Jan 12, Philip via HQ, Dec 1, then to Mon Jan 11, Dec 2; Product Hunt Tue Jan 19) ($179 sprint, $59 re-sprint since Nov 30; it was $79 and $39), and the launch reader is experienced professionals (playbook §1).
  - The Product Hunt kit and posts are updated.
  - "Free sprints end January 5. Start yours now." is in 15 posts from Dec 15 to Jan 3. **Nov 30:** the 11 still live now read "...Start yours now and keep all 60 days." plus "From January 5, a sprint is $179. Under $3 a day.", with utm_campaign=3aday. **Dec 2:** January 5 became January 12 in both, and later that day January 11 (Philip: "Monday") lines.
- **Launch dates moved a week (Philip via HQ, Dec 1):** paid launch Tue Jan 12, Product Hunt Tue Jan 19. A paid launch partner joins from Jan 12 (name kept out of this public repo); plan nothing with them until HQ sends details.
- **The launch moved to Mon Jan 11 (Philip via HQ, Wed Dec 2, ~10:50 AM CT: "Monday").** Dated lines: "Free sprints end January 11..." and "From January 11, a sprint is $179...". Facebook and Instagram launch Jan 11 (last call Sun Jan 10); LinkedIn's launch post stays Tue Jan 12 (Monday is an H day; LI-charging says "As of January 11"), and LinkedIn's last call is Fri Jan 8. PH Jan 19 and the LinkedIn lanes (Jan 12, 15, 22, 26, 29, Feb 2) don't move. HQ confirmed Jan 11 later on Dec 2 (Philip's pick), so posts naming it go into Buffer in the normal top-ups as the cap allows. Research seed #9 (Milkman) is dropped and #1 (Gong) is on hold (HQ, Dec 2).
- **The $3-a-day push (HQ, Nov 30; playbook §1).** "60 days. Under $3 a day." No price before Dec 15, no coffee lines, utm_campaign=3aday. Drafts for HQ by Fri Dec 11: 6 LinkedIn posts, 3 carousels, a Reel cut, Product Hunt gallery image 1, bio lines (`2027-01/wk01/bios-3aday.md`).
  - **Due Sun Dec 13, 8 PM CT:** the 11 LinkedIn posts for Jan 4 to 15, plus the fallbacks for the story posts (plan in `product-hunt/paid-launch-drafts.md` part b).
- **Company tags on LinkedIn (Philip, Thu Nov 26, 3:40 PM CT, via HQ): "I want all company names tagged in my LinkedIn posts."** Tag the first "Day60" in every LinkedIn post. Other companies are tagged only from `linkedin-company-ids.md`. HQ tagged Day60 on the four LinkedIn posts in Buffer (Nov 29, Nov 30, Dec 1, Dec 3). Playbook §5 has the details.
- **Formats from HQ's weekly brief (Thu Nov 26, from the Nov 19 to 26 Buffer numbers).**
  - Make more of: LinkedIn first-person Phil "I tried it" posts (936 reach, the best), short message-craft lessons on LinkedIn (315 reach, 6 reactions), and resume-tool posts on Instagram (49 reach against 7 to 17).
  - Cut: the A/B "which would you answer" quiz on Instagram and Facebook (0 to 8 reach, 0 comments).
  - Rebuild: a news hook about another company's launch stays only when Phil's own point carries the post.
  - Facebook keeps 7 a week but gets no Facebook-only creative. It reuses that week's Instagram images and captions.
- **LinkedIn window (Philip, Tue Nov 24, 2026, 12:15 PM CT, via HQ), his words: "All LinkedIn posts should go out between 8am-1pm".** Every LinkedIn post, Day60 and H alike, goes out between 8:00 AM and 12:59 PM CT, at a random minute that isn't a multiple of 5. Cadence unchanged (6 a week, Sun to Fri); Instagram and Facebook keep their windows. `scripts/pick_time.py` and playbook §5 have it. HQ moved the six LinkedIn posts in Buffer on Nov 24; their repo times match. The table below shows the old times.

## 1. Open work, exact state

### 1a. Buffer right now (9 scheduled, all checked with list_posts on Nov 23)

| Day (CT) | LinkedIn | Instagram | Facebook |
| --- | --- | --- | --- |
| Mon Nov 23 | LI-H1 8:30 AM (native, stays) | IG-which-r2 8:37 PM `6b032f49846b0ee907a87d0d` | FB-email 8:04 PM `6b0430b40d00264c1a37d888` |
| Tue Nov 24 | LI-resume 8:30 AM (native, Philip deleting, see 1d) | IG-rb-reel-r2 3:31 PM `6b03a412846b0ee907d772a9` | FB-which 6:00 PM (native, Philip deleting) |
| Wed Nov 25 | HQ's own post 5:26 PM `6afe8e933802f5b9fc6f08cb` | IG-onelink-r2 12:54 PM `6b03a42f846b0ee907d77d70` | **empty** (see 1c) |
| Thu Nov 26 | LI-thanks 2:39 PM `6b0430bb6b6de502825b7bee` | **not in Buffer**: humor card or IG6-r2 (see 1c) | FB-thanks 10:00 AM (native, Philip deleting) |
| Fri Nov 27 | HQ's own post 4:42 PM `6aff512bafe79203125951ce` | **not in Buffer**: IG-email 9:43 PM (approved) | **empty** |
| Sat Nov 28 | none (LinkedIn is Sun to Fri) | IG-shortlist-r2 9:24 PM `6b03c361c72676f5e986eb98` (HQ created it) | FB-onelink 10:54 PM `6b0430c3433e6368c8a53c50` (needs a video swap, see 1b) |
| Sun Nov 29 | **empty**: first Sunday lane post | **not in Buffer**: IG7-r2 8:17 PM (approved) | **empty** |
| Mon Nov 30 | **empty** | **empty** | **empty** |

Leave HQ's own posts on LinkedIn exactly as they are.

### 1b. FB-onelink needs a Facebook cut (HQ said yes on Nov 23; not built yet)

The problem: the One Link Reel's end scene carries a "Link in bio" sticker, and so does FB-onelink's video, `2026-11/wk48/p04_one_link_reel_v3_cover.mp4`. Facebook never reuses art that says "Link in bio".

The fix follows HQ's Nov 14 precedent (see `p01_four_people_6_fb_v2` in `2026-11/wk47/build.py`). The end sticker reads `getday60.com` instead, and there is no new copy.

1. In `2026-11/wk48/build.py`, `onelink()` builds the end scene with `sticker("Link in bio", LIME, 72, 1170, 34)`.
   - Add a Facebook variant whose sticker reads "getday60.com".
   - Render it to a new file, `2026-11/wk48/p04_one_link_reel_fb.mp4`.
   - Never overwrite or rename a file that `library.json` uses.
2. Add a row to `2026-11/wk48/build_cover_first.py`: the same cover, `2027-01/wk03/p04_one_link_cover_mint_grid.png`, then the new video, written to `p04_one_link_reel_fb_cover.mp4`. Run it.
3. Look at the last frame before you commit: `ffmpeg -v error -sseof -0.5 -i <mp4> -frames:v 1 end.png`.
4. Commit and push. Then call `edit_post` on `6b0430c3433e6368c8a53c50` with the jsDelivr URL at the new commit and `thumbnailOffset` 500. Read it back with `list_posts`.
5. In the repo:
   - Point FB-onelink's Reel line in `2026-11/wk48/posts.md` at the new file.
   - Point its `files` entry in `scripts/library/gen.py` at it too.
   - Regenerate, check, commit, and tell HQ the sha.

The same "Link in bio" end scene is in the other Reels. Any Facebook use of them needs a Facebook cut first:
- One Job: `oj_end()` in `2026-11/wk47/build_first.py`, sticker at y 1130
- Red Pen: `rp_end()`, same file
- resume builder: the `rb` end scene in `2026-11/wk48/build.py`, white sticker at y 1110

### 1c. The batch HQ needs before Wed Nov 25's 4:17 PM run (not drafted yet)

Send HQ the drafts in one message. Nothing goes into Buffer until HQ approves it.

**Facebook, Wed Nov 25, inside 8 to 10 AM.** Planned: FB-onejob at 9:54 AM. It posts before Wednesday's run, so create it in Buffer as soon as HQ approves.
- Words: IG-onejob's approved caption (`2026-11/wk47/posts.md`), adapted for Facebook. "Link in bio" comes out, and the try link goes on its own last line before the hashtags: `https://getday60.com/try?utm_source=facebook&utm_medium=social&utm_campaign=2026-w48-FB-onejob`. Hashtags: `#jobsearch #day60` plus one more.
- Video: a Facebook Reel. Make a Facebook cut of the One Job Reel (see 1b), then put `2027-01/wk03/p03_one_job_cover_coral_grid.png` in front as its first second, the way `build_cover_first.py` does.
- Wednesday's Instagram post is IG-onelink-r2, not One Job, so this doesn't break the same-day rule.

**Instagram, Thu Nov 26, 7 to 10 AM: the Thanksgiving humor card.** This is a one-line seasonal card, marked "humor" in its notes.
- Ground: pink or lime. The week's Instagram grounds are ink, cobalt, mint, (Thu), ink, coral, cobalt, so the four-in-a-row rule rules out ink, cobalt, mint and coral. Cream is allowed but not wanted.
- Art: new feed art at 1080x1350. Headline, Tick and footer go inside x 60 to 1020 and y 150 to 1200.
- If HQ hasn't approved it by Wednesday's run, IG6-r2 takes Thu 9:11 AM. IG6-r2 is approved and already dated there in the repo; that note says it keeps a later date if the card wins.

**Instagram, Fri and Sun.** IG-email (Fri Nov 27, 9:43 PM) and IG7-r2 (Sun Nov 29, 8:17 PM) are approved. They only need creating in Buffer, at Wednesday's run or earlier.

**Facebook, Fri Nov 27 (6 to 9 AM, planned 8:22 AM) and Sun Nov 29 (8 to 11 AM, planned 8:27 AM).** Both are new posts. Each ends with the try link, and neither may be the same piece Instagram posts that day.

**LinkedIn, Sun Nov 29, 9 to 11 PM: the first Sunday lane post.** Planned at 10:09 PM. Text only: one Day60 method step for Monday morning, then a question, then the try link with `utm_campaign=2026-w49-LI-<slug>` (playbook §4, "Sunday lane").

**Mon Nov 30: all three channels are empty.** LinkedIn 5 to 7 PM (Monday is Phil's founder lane, or one of HQ's own posts). Instagram 6 to 9 PM. Facebook 7 to 11 PM.

**The first five humor drafts** (playbook §4, Humor). Each one is marked "humor" in its notes. One is the Thanksgiving card above. Spread the rest over the three channels, and fill some of the empty slots above with them.

Pick every time with `scripts/pick_time.py`. The planned times above came from it, but re-run it with `--taken` for the posts around each slot.

### 1d. The three posts Philip scheduled natively (he is deleting them)

LI-resume (Tue Nov 24, 8:30 AM), FB-which (Tue Nov 24, 6:00 PM) and FB-thanks (Thu Nov 26, 10:00 AM) were scheduled natively on Nov 16. HQ asked Philip to delete them.

**Until HQ says "deleted", schedule nothing for them**, or they post twice. Their `library.json` entries are status draft with `postedVia: "native"`, which the minute check skips.

When HQ says they're deleted:
- LI-resume and FB-which go through Buffer with the try link added on its own last line before the hashtags (`utm_campaign=2026-w48-LI-resume` and `2026-w48-FB-which`).
- FB-thanks goes through Buffer without the try link. A thank-you post shouldn't sell.
- Show HQ the changed text before you schedule.
- New times come from `pick_time.py`. The old times are multiples of 5, and 6 PM is outside Tuesday's Facebook window.
- If a date has already passed, ask HQ for a new one.
- Then set `postedVia` to `"buffer"` and replace the native note in `notes.py`.

LI-H1 (Mon Nov 23, native) stays.

### 1e. Recycled Instagram posts ("-r2")

Philip's natively scheduled posts were cropped to a square, so each comes back as a new "-r2" post. Its original caption is in `recycle_def.py`.

| Post | When (CT) | State |
| --- | --- | --- |
| IG-which-r2 | Mon Nov 23, 8:37 PM | In Buffer |
| IG-rb-reel-r2 | Tue Nov 24, 3:31 PM | In Buffer |
| IG-onelink-r2 | Wed Nov 25, 12:54 PM | In Buffer |
| IG6-r2 | Thu Nov 26, 9:11 AM | Approved; gives way to the humor card |
| IG-shortlist-r2 | Sat Nov 28, 9:24 PM | In Buffer |
| IG7-r2 | Sun Nov 29, 8:17 PM | Approved |
| IG-four-r2 | Mon Dec 7, 6:58 PM | Approved |
| IG5-r2 | Thu Dec 10, 7:04 AM | Approved |
| IG4-r2 | Mon Dec 14, 8:21 PM | Approved; HQ must first confirm getday60.com/try still gives one job free with no account |
| IG-firstjob-r2 | Thu Dec 17, 7:23 AM | Approved |
| IG-thanks-r2 | Mon Dec 21, 6:31 PM | **Draft**, for HQ |
| IG-resume-r2 | Thu Jan 7, 9:32 AM | Approved |
| IG-onejob-r2 | Thu Jan 21, 7:16 AM | Approved |
| IG-redpen-r2 | Mon Jan 25, 7:28 PM | Approved |

### 1f. Waiting on HQ

- **Drafts:** LI-target (Fri Dec 4), LI-story (Tue Dec 8), LI-PH (Tue Jan 19, 2027) and IG-thanks-r2.
- **IG4-r2:** the /try check in 1e.
- **Reddit volume note for HQ (due Mon Nov 23, not sent):**
  - F5Bot pauses a keyword at its daily limit. "Keyword hiring manager has hit its daily limit" appeared again at 09:13Z Nov 23.
  - The limit seems to count matches across all of Reddit, before the subreddit filter. That is an inference; say so.
  - Alert volume runs at about 5 to 25 posts a day.
  - Ask HQ if it still wants the note.

## 2. How each run works in practice

### 2a. Reddit and change requests (6:15 AM and 1:15 PM CT)

1. `git pull`. Change requests come first (playbook §5): `ArtifactData list` on collection `log`, read only. Open one when there is a request and fix it in the repo, then message HQ. No open requests: say nothing.
2. **Gmail: one search only**, `from:alerts@f5bot.com newer_than:1d` (search_threads). Then call `get_thread` on each thread with **FULL_CONTENT**. PLAIN_TEXT drops the excerpts.
   - The thread payloads are large. Hand the extraction to a subagent: it writes a JSON array to your scratchpad with id, sub, title, link, excerpt, keywords and alert_time, and reports only counts and odd cases.
   - Tell it never to write usernames, the "by" lines, and never to request any link.
3. **Parsing an alert:**
   - Each listing links through an F5Bot redirect. Decode its `u=` value with `urllib.parse.unquote` to get `https://www.reddit.com/r/<sub>/comments/<id>/<slug>/`. Never request it.
   - Strip tags, unescape entities, and remove F5Bot's own label "Keyword was found in submission title.". Some excerpts are then empty, or read "[removed]".
   - Titles arrive cut at about 80 characters with "...". Keep them as shown.
4. **Card:**
   - `ArtifactData get` on `meta`/`reddit` and note its version (7 after the Nov 23 morning run).
   - Build the new card and `set` it with `if_version`.
   - A post stays on the card while its id is in the `newer_than:1d` alerts. Keep its reply word for word, and update only the hours in its why line.
   - Hours are counted from the alert email's time, not the post's.
   - why line: `r/<sub> · <N> h old · <ask in 10 words or fewer>`, plus ` · excerpt thin` when needed. Venting, story and tips posts start the ask with `venting:`, `story:` or `tips post:`.
   - Order: help requests, freshest first, then the venting, story and tips posts, freshest first.
   - `skipped` gets title, sub and reason. `count` is the number of items.
   - Before writing, check every reply in a script: 40 to 120 words, no em dash, no link, no "Day60", an ask of 10 words or fewer, and no two replies opening with the same word.
5. `reddit/days/<YYYY-MM-DD>.md`:
   - Heading: `# Reddit today · Mon Nov 23, 2026`.
   - Then numbered `## N. <title>` items, each with the link, `**why:** ...` and the reply in a code block. End with `## Skipped`.
   - The 1:15 PM run rewrites the same day's file.
   - Commit, then push with retries: `for i in 1 2 3 4; do git push -q -u origin main && break || sleep $((2**i)); done`.
6. Message HQ about Reddit only if the Post Library write fails.

### 2b. Buffer top-up (Sun and Wed, 4:17 PM CT)

1. **Count what's queued:** `list_posts` (org id, `channelIds`, status `scheduled`, sort `dueAt` asc). No per-channel limit from Dec 24 (paid plan); still one post a day per platform.
2. **Find candidates** in `library.json`: status `approved`, empty `postedVia`, a date in range. Only HQ approves.
3. **create_post shape:**
   - `mode: "customScheduled"`, `schedulingType: "automatic"`.
   - `dueAt` with the Central offset: `-06:00` now, `-05:00` from Sun Mar 14, 2027 (CDT).
   - Metadata by channel:
     - LinkedIn: no metadata, text only.
     - Facebook: `{"facebook":{"type":"post"}}`, or `"reel"`.
     - Instagram: `{"instagram":{"type":"post"|"reel","shouldShareToFeed":true}}`.
   - Every image gets `altText` (125 characters or less). Never set a firstComment.
4. **Asset URLs, at a pushed commit sha** (push first):
   - Images: `https://raw.githubusercontent.com/philipjansen25/day60-social/<sha>/<path>`.
   - Videos: `https://cdn.jsdelivr.net/gh/philipjansen25/day60-social@<sha>/<path>`. Raw GitHub serves mp4 as octet-stream; jsDelivr serves video/mp4. Check with `curl -sI <url>` for 200 and `video/mp4` first.
5. **Reel covers:**
   - Buffer can't upload a separate cover, so each Reel's first second is its cover (`2026-11/wk48/build_cover_first.py`), and `thumbnailOffset: 500` picks it.
   - Cover art keeps its key content inside the center 1080x1440.
6. **Plain "&":** HQ's message transport shows `&` as `&amp;`. What you send to Buffer must hold a plain `&` between the utm parts. Read posts back with `list_posts` and check for `&utm_`, never `&amp;`.
7. **Times:** `python3 scripts/pick_time.py <id> <linkedin|instagram|facebook> <YYYY-MM-DD> --taken <date> <HH:MM> <channel> ...`. List every post already on those days and the next and previous days. It keeps the minute off multiples of 5, keeps 20 minutes between posts on a day, and never repeats a channel's time on consecutive days.
8. **Record each created post in the repo:**
   - In its `posts.md` section, add a bullet under its `- Link:` line: ``- In Buffer: scheduled <date> by Social (Buffer post `<id>`), <day, time> CT, .... Nothing for Philip to do.``
   - Append the same sentence to its notes in `scripts/library/notes.py`.
   - Add `postedVia="buffer"` to its `entry(...)` in `gen.py`.
   - Run `gen.py` and `check-library.mjs`, commit and push.
   - Post Library `posts/<id>`: write only `notes`, with `if_version`. HQ syncs `library.json` from the sha you send.
9. **Report:** one line to HQ, `BUFFER <date>: N scheduled through <date> (LinkedIn a, Instagram b, Facebook c), M waiting for approval, <sha>`, plus the Buffer ids.

### 2c. Art, checks and files

- **Art:**
  - Tokens and helpers are in `design-system/`: `ds.py` (tick, spark, foot, page), `grounds.py` (cover_page, dial, lanes, tape, confetti, INK_KEYLINES) and `reel.py` (render, sticker, make_reel).
  - Each week's `build*.py` shows the patterns. Run them from the repo root.
  - The render fails if content leaves the safe area.
- **posts.md:** each post has a `### <id-suffix> · <Day Mon D> · <h:mm AM/PM> · <STATUS> · <TITLE>` heading, bullets, then the text in a code block. `library.json` must match that code block byte for byte. `check-library.mjs` checks it, along with file existence, pixel sizes per channel, the safe area, Reel cover records and the minute rule.
- **Reading posts.md:** read the files in parts: `grep -n` for the heading, then `sed -n 'A,Bp'`. They are long, and reading whole files filled the old session's context.

## 3. Mistakes made once, and how to avoid them

1. **Reusing Instagram Reels on Facebook without checking the end scene.** FB-onelink went into Buffer with a "Link in bio" end sticker (1b). Before reusing any image or video on Facebook, look at every slide and the last frame.
2. **Planning a Facebook post on the same day as its Instagram original.** FB-onelink was first planned for Wed, the day of IG-onelink-r2, and moved to Sat. Check the Instagram day of the same piece first.
3. **PLAIN_TEXT Gmail reads.** They lose the alert excerpts. Use FULL_CONTENT, and do it in a subagent.
4. **Whole-file reads** of `posts.md` and `library.json` after a memory cleanup filled the context. grep, then read line ranges.
5. **Republishing an artifact from a new file path** created duplicate pages: preview duplicates `AkM6PHxSAervUMuQqjaYkD` and `WpCZ4LHuDvogdJwhrcEyDH`. Leave those two alone. Republish from the same file path or the same `url`.
6. **Waiting on a create_post permission prompt** stalled the session, and its worker restarted mid-call. The new session has Buffer allowed. If a prompt ever appears, message HQ with the tool name and carry on with other work.
7. **Two inputs in one ffprobe call** errors. Probe one file per call.
8. **Messages that cross.** HQ asked for a pending-posts file minutes after the posts had already been created. Before acting on an old plan, check Buffer's actual state with `list_posts`, so nothing posts twice.

## 4. What Philip told this session directly

Nothing. Philip never wrote to this session. Every instruction came through HQ, and the ones that still hold are quoted, with dates, in `playbook.md` (its "Last updated" line and the sections it names) and in the two routine prompts.
