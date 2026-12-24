"""The process series goes weekly on every channel from the first week of January (Philip, Dec 24, via HQ: "Reschedule as needed").
Rows and dates copied from the Post Library, Dec 24. Posts whose new date HQ holds have none here."""
import notes
from batch_w51 import FB_N, IG_N, LI_N

S = "Series: a proven process you run yourself (playbook \u00a73). Weekly on each channel (Philip, Dec 24, via HQ)."
ROWS = [('2027-w04',
  'IG-process-google',
  'instagram',
  '2027-01-12',
  '16:46',
  'approved',
  'Four applications to Google',
  'carousel',
  [('evergreen/process_google_1.png', "Phil's own search: four applications to Google. The one that worked ran on a process."),
   ('evergreen/process_google_2.png', 'One, two, three, then the fourth. It took Phil four applications to get hired at Google.'),
   ('evergreen/process_google_3.png', 'The process, step by step: pick the job, find the 4 people, write to each, follow up, prepare.'),
   ('evergreen/process_google_4.png', 'A proven process: Phil ran it on his own job search. Yours will look different. The method is the same.')]),
 ('2027-w06',
  'FB-process-coach',
  'facebook',
  '2027-01-14',
  '10:34',
  'approved',
  'Bring your coach one page',
  'image',
  [('evergreen/process_coach_cobalt.png', 'Bring your coach one page: the job you want, the 4 people, the note you sent, what came back.')]),
 ('2027-w08', 'LI-process-nextjob', 'linkedin', '2027-01-14', '09:38', 'approved', 'What carries to the next job', 'text', []),
 ('2027-w10',
  'IG-process-onepage',
  'instagram',
  '2027-01-19',
  '17:09',
  'approved',
  'One page for one job',
  'carousel',
  [('evergreen/process_onepage_1.png', 'One page for one job, to print or copy. Phil ran this process on his own job search.'),
   ('evergreen/process_onepage_2.png', 'Blank sheet: the job, one problem, four people with boxes for day 0, 2 and 7, three things to bring.'),
   ('evergreen/process_onepage_3.png', 'The same sheet filled in with an invented example: Account Executive at a small software firm.')]),
 ('2027-w12',
  'FB-process-sales',
  'facebook',
  '2027-01-21',
  '09:08',
  'approved',
  'Ask a salesperson how',
  'image',
  [('evergreen/process_salesperson_lime.png', "Ask a salesperson how they do it: how do you start with someone who's never heard of you?")])]
BASE = {"linkedin": LI_N, "instagram": IG_N, "facebook": FB_N}
for w, p, ch, d, t, st, ti, fo, fs in ROWS:
    notes.NOTES[f"{w}-{p}"] = BASE[ch] + [S, "Words approved by HQ (Dec 24)." if st == "approved" else "Words approved by HQ (Dec 24). DRAFT until Philip reads it; HQ shows it to him."]
notes.NOTES["2027-w08-LI-process-nextjob"] = ["Day60 fill (H lane empty)"] + notes.NOTES["2027-w08-LI-process-nextjob"][:-1] + ["APPROVED as written (Philip, Dec 24, via HQ). HQ loads it as a LinkedIn slot frees."]
LATER = {f"{r[0]}-{r[1]}" for r in ROWS}
MOVES = {  # id: (date, time, what the note says)
    "2027-w03-LI-process": ("2027-01-05", "10:38", "Moved up from Jan 19. Buffer ID: 6b19d735c48a849739601b47 (HQ, Dec 24; read back by Social). Don't load again."),
    "2027-w02-IG-process": ("2027-01-05", "15:41", "Moved up from Jan 10; same Buffer post."),
    "2027-w02-FB-process": ("2027-01-06", "09:17", "Moved up from Jan 12; same Buffer post."),
    "2027-w01-LI-varemail": ("2027-01-19", "09:39", "Moved from Jan 5: LI-process takes it. OUT of Buffer (HQ, Dec 24); load it again for this date."),
    "2027-w01-IG-varplan": ("2027-01-10", "12:14", "Moved from Jan 5 (HQ, Dec 24); same Buffer post."),
    "2027-w01-FB-varplan": ("2027-01-12", "07:02", "Moved from Jan 6 (HQ, Dec 24); same Buffer post."),
}
HELD = ["2027-w02-IG-problems", "2027-w02-FB-problems", "2026-w52-LI-200chars", "2027-w03-IG-onfile", "2027-w03-FB-four-r2"]


def specs(entry):
    return [entry(w, p, channel=ch, date=d, time=t, status=st, title=ti, format=fo, files=[{"path": a, "alt": b} for a, b in fs])
            for w, p, ch, d, t, st, ti, fo, fs in ROWS]


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, (d, t, why) in MOVES.items():
        by[i]["date"], by[i]["time"] = d, t
        by[i]["notes"] += "\n" + why
    for i in HELD:
        by[i]["date"] = ""
        by[i]["notes"] = "UNDATED (HQ, Dec 24): the process series takes its day; HQ holds the new date.\n" + by[i]["notes"]
    by["2027-w01-IG-instead"]["notes"] += "\nCover slide moved from ink to cobalt (Dec 24): IG-process, on ink, now runs the next day. Same words."
