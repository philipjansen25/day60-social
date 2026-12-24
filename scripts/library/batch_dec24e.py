"""Process series, weekly on each channel: 19 new posts plus LI-process-afterno (HQ, Dec 24).
Rows and texts copied from the Post Library. Rows whose date HQ holds have none here."""
import notes
from batch_w51 import FB_N, IG_N, LI_N

S = "Series: a proven process you run yourself (playbook \u00a73). Weekly on each channel (Philip, Dec 24, via HQ)."
U = "UNDATED (HQ, Dec 24): HQ holds the date."
ROWS = [('2027-w03', 'LI-process-employed', 'linkedin', '2027-01-18', '10:52', 'approved', 'Two jobs at once', 'text', []),
 ('2027-w04', 'LI-process-pickjob', 'linkedin', '', '10:09', 'approved', 'The step that decides the rest', 'text', []),
 ('2027-w05', 'LI-process-quietweek', 'linkedin', '', '09:21', 'approved', 'The week nobody writes back', 'text', []),
 ('2027-w06', 'LI-process-goodweek', 'linkedin', '', '10:18', 'approved', 'The risk in a good week', 'text', []),
 ('2027-w07', 'LI-process-prepare', 'linkedin', '', '12:43', 'approved', 'An interview is a meeting', 'text', []),
 ('2027-w08', 'LI-process-review', 'linkedin', '', '09:38', 'approved', 'Three questions a manager asks', 'text', []),
 ('2027-w09', 'LI-process-keepit', 'linkedin', '', '10:23', 'approved', 'Save the search you finished', 'text', []),
 ('2027-w04',
  'IG-process-closeit',
  'instagram',
  '',
  '13:53',
  'approved',
  'When a job is done',
  'image',
  [('evergreen/process_closeit_pink.png', "How to know a job is done: they said no, day 7 passed with no reply, or you don't want it.")]),
 ('2027-w05',
  'IG-process-keepnotes',
  'instagram',
  '',
  '18:52',
  'approved',
  'Four things worth keeping',
  'image',
  [('evergreen/process_keepnotes_coral.png',
    "Four things to keep from every job: who answered, what you asked, what they said, what you'd change.")]),
 ('2027-w06',
  'IG-process-day2',
  'instagram',
  '',
  '18:01',
  'approved',
  'Day 2 needs something new',
  'image',
  [('evergreen/process_day2_coral.png', 'Day 2: a follow-up needs something new. A thing you read, a thing you finished, or a better question.')]),
 ('2027-w07',
  'IG-process-board',
  'instagram',
  '',
  '18:34',
  'approved',
  'Three jobs, three next steps',
  'image',
  [('evergreen/process_board_pink.png', 'An invented example. Three jobs, three next steps: write the notes, follow up Tuesday, prepare.')]),
 ('2027-w08',
  'IG-process-changeone',
  'instagram',
  '',
  '07:28',
  'approved',
  'Change one thing',
  'image',
  [('evergreen/process_changeone_mint.png',
    'After a slow week, change one thing, not all four: the first line, the person, the proof or the question.')]),
 ('2027-w09',
  'IG-process-missing',
  'instagram',
  '',
  '12:03',
  'approved',
  'Three of the four people',
  'image',
  [('evergreen/process_missing_ink.png', "Only found three of the four people? Write to the three. Then ask one of them: who's the fourth?")]),
 ('2027-w04',
  'FB-process-dayafter',
  'facebook',
  '',
  '08:03',
  'approved',
  'The day after a no',
  'image',
  [('evergreen/process_dayafter_mint.png', 'The day after a no: coffee first, then the next step. "Want to show me the next one?"')]),
 ('2027-w05',
  'FB-process-place',
  'facebook',
  '',
  '10:33',
  'approved',
  'Give the job search a chair',
  'image',
  [('evergreen/process_place_coral.png', "Give the job search a chair: one chair, one notebook, one job at a time. When you leave it, you're off.")]),
 ('2027-w06',
  'FB-process-secondreader',
  'facebook',
  '',
  '09:26',
  'approved',
  "Be someone's second reader",
  'image',
  [('evergreen/process_secondreader_cobalt.png', "Be someone's second reader. Two questions: Is it about them? Can they answer it?")]),
 ('2027-w07',
  'FB-process-restart',
  'facebook',
  '',
  '10:51',
  'approved',
  'Missed a week?',
  'image',
  [('evergreen/process_restart_lime.png', 'Missed a week? Pick up where you stopped. Find the last thing you did, then do the next one.')]),
 ('2027-w08',
  'FB-process-keepname',
  'facebook',
  '',
  '07:59',
  'approved',
  'Keep the person',
  'image',
  [('evergreen/process_keepname_pink.png', 'The job said no. Keep the person: their name, what they told you, and when to write again.')]),
 ('2027-w09',
  'FB-process-celebrate',
  'facebook',
  '',
  '08:57',
  'approved',
  'Celebrate the step',
  'image',
  [('evergreen/process_celebrate_mint.png', 'Celebrate the step, not just the offer. "You sent it? Good. Dinner\'s on me."')]),
 ('2027-w13', 'LI-process-afterno', 'linkedin', '', '10:46', 'approved', 'After a no, find the step', 'text', [])]
BASE = {"linkedin": LI_N, "instagram": IG_N, "facebook": FB_N}
for w, p, ch, d, t, st, ti, fo, fs in ROWS:
    n = BASE[ch] + [S, "APPROVED as written (Philip, Dec 24, via HQ). A new wording needs his yes again." if ch == "linkedin" else "Approved by HQ (Dec 24)."]
    if ch == "linkedin":
        n = ["Day60 fill (H lane empty)"] + n
    if not d:
        n = [U] + n
    notes.NOTES[f"{w}-{p}"] = n
LATER = {f"{r[0]}-{r[1]}" for r in ROWS}
HELD = {'2026-w49-LI-3touch': '11:09',
 '2026-w49-LI-hiringside': '10:18',
 '2026-w50-LI-asks': '10:06',
 '2026-w50-LI-findhm': '09:44',
 '2026-w51-LI-person': '09:48',
 '2026-w51-LI-resume': '12:02',
 '2026-w52-LI-200chars': '10:08',
 '2026-w52-LI-answerno': '11:06',
 '2026-w52-LI-earlycareer': '08:38',
 '2026-w52-LI-nopremium': '12:12',
 '2026-w52-LI-prep': '09:06',
 '2026-w52-LI-thankyou': '12:21',
 '2027-w02-FB-problems': '07:44',
 '2027-w02-IG-problems': '22:06',
 '2027-w02-LI-jan12': '10:39',
 '2027-w03-FB-four-r2': '10:57',
 '2027-w03-IG-onfile': '16:33',
 '2027-w03-LI-onejob': '12:37'}  # id: time of day; HQ holds the date


def specs(entry):
    return [entry(w, p, channel=ch, date=d, time=t, status=st, title=ti, format=fo, files=[{"path": a, "alt": b} for a, b in fs])
            for w, p, ch, d, t, st, ti, fo, fs in ROWS]


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, t in HELD.items():
        by[i]["date"], by[i]["time"] = "", t
        if not by[i]["notes"].startswith("UNDATED"):
            by[i]["notes"] = "UNDATED (HQ, Dec 24): HQ holds the new date.\n" + by[i]["notes"]
    for i, why in (("2027-w04-LI-resprint", "Retired (Phil, Dec 22, via HQ)."), ("2027-w04-LI-oneplaybook", "Its slot went to another post; HQ retired it (read from the Post Library, Dec 24)."),
                   ("2026-w51-LI-podcooley", "Its day went to LI-process-nextjob (HQ, Dec 24). Don't load.")):
        by[i]["status"], by[i]["date"] = "replaced", ""
        by[i]["notes"] = "UNDATED. " + why + "\n" + by[i]["notes"]
