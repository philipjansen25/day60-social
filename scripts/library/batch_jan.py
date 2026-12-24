"""Instagram and Facebook drafts, Tue Jan 12 to Mon Jan 25 (Social, Dec 24; Philip via HQ: write January and February early).
Text from the "Instagram and Facebook drafts" sections of 2027-01/wk02, wk03 and wk04 posts.md byte for byte."""
import notes
from batch_w51 import IG_N, FB_N

DRAFT = "Drafted by Social (Dec 24), for HQ's approval."
NEW = [
    ('2027-w02', 'IG-problems', '2027-01-12', '16:46', "A posting lists the team's problems", '2027-01/wk02/p01_problem_list_coral.png', ''),
    ('2027-w02', 'FB-problems', '2027-01-14', '10:34', "A posting lists the team's problems", '2027-01/wk02/p01_problem_list_coral.png', ''),
    ('2027-w02', 'IG-entrylevel', '2027-01-14', '07:22', 'Entry level, 5 years required', '2027-01/wk02/p02_entry_level_cobalt.png', 'humor'),
    ('2027-w02', 'FB-entrylevel', '2027-01-16', '22:22', 'Entry level, 5 years required', '2027-01/wk02/p02_entry_level_cobalt.png', 'humor'),
    ('2027-w02', 'IG-yourself', '2027-01-15', '22:08', 'Three sentences about yourself', '2027-01/wk02/p03_about_yourself_ink.png', ''),
    ('2027-w03', 'FB-yourself', '2027-01-17', '08:59', 'Three sentences about yourself', '2027-01/wk02/p03_about_yourself_ink.png', ''),
    ('2027-w03', 'IG-oneask', '2027-01-17', '22:09', 'Make one clear ask', '2027-01/wk02/p04_one_ask_pink.png', ''),
    ('2027-w03', 'FB-oneask', '2027-01-18', '19:02', 'Make one clear ask', '2027-01/wk02/p04_one_ask_pink.png', ''),
    ('2027-w03', 'IG-outloud', '2027-01-18', '20:16', 'Say it out loud first', '2027-01/wk02/p05_out_loud_mint.png', ''),
    ('2027-w03', 'FB-outloud', '2027-01-19', '08:57', 'Say it out loud first', '2027-01/wk02/p05_out_loud_mint.png', ''),
    ('2027-w03', 'IG-onfile', '2027-01-19', '17:09', 'Your resume is on file', '2027-01/wk02/p06_on_file_cobalt.png', 'humor'),
    ('2027-w03', 'FB-onfile', '2027-01-20', '08:02', 'Your resume is on file', '2027-01/wk02/p06_on_file_cobalt.png', 'humor'),
    ('2027-w03', 'FB-four-r2', '2027-01-21', '09:08', 'Four people who decide', '2026-11/wk47/p01_four_people_1_ink_safe.png', ''),
    ('2027-w03', 'IG-nonumbers', '2027-01-22', '21:06', 'Proof without any numbers', '2027-01/wk02/p07_no_numbers_ink.png', ''),
    ('2027-w03', 'FB-email-r2', '2027-01-22', '06:27', 'Email the person: which one?', '2026-11/wk49/p01_which_person_1_ink.png', ''),
    ('2027-w03', 'IG-newname', '2027-01-23', '20:04', 'Your old job, their words', '2027-01/wk02/p08_new_name_pink.png', ''),
    ('2027-w03', 'FB-nonumbers', '2027-01-23', '21:02', 'Proof without any numbers', '2027-01/wk02/p07_no_numbers_ink.png', ''),
    ('2027-w04', 'IG-piles', '2027-01-24', '20:27', 'Sort your jobs into piles', '2027-01/wk02/p09_three_piles_cobalt.png', ''),
    ('2027-w04', 'FB-newname', '2027-01-24', '08:29', 'Your old job, their words', '2027-01/wk02/p08_new_name_pink.png', ''),
    ('2027-w04', 'FB-piles', '2027-01-25', '21:23', 'Sort your jobs into piles', '2027-01/wk02/p09_three_piles_cobalt.png', ''),
]
NOTES_JAN = {f"{w}-{p}": (IG_N if p.startswith("IG") else FB_N) + [DRAFT] + ([h] if h else []) for (w, p, d, t, ti, a, h) in NEW}
LATER = set(NOTES_JAN)


def specs(entry, one):
    notes.NOTES.update(NOTES_JAN)
    return [entry(w, p, channel="instagram" if p.startswith("IG") else "facebook", date=d, time=t, title=ti,
                  format="image", status="draft", files=one(w, p, a)) for (w, p, d, t, ti, a, h) in NEW]


def record(SPECS):
    e = {x["id"]: x for x in SPECS}["2026-w47-IG-resume-r2"]
    e["date"] = "2027-01-16"
    e["notes"] += ("\nMoved from Fri Jan 22 to Sat Jan 16 (Social, Dec 24, HQ agreed): two lime covers sat two days apart "
                   "in the Instagram grid.")

    # HQ, Dec 24: batches 1 and 2 approved as written; LI-ats and LI-stages take January Tuesdays.
    by = {x["id"]: x for x in SPECS}
    for i in NOTES_JAN:
        by[i]["status"] = "approved"
        by[i]["notes"] += "\nApproved by HQ as written (Dec 24)."
    for i, day in (("2026-w50-LI-ats", "2027-01-12"), ("2026-w51-LI-stages", "2027-01-19")):
        by[i]["date"] = day
        by[i]["notes"] = "\n".join(l for l in by[i]["notes"].split("\n") if "BENCHED" not in l) + (
            "\nMoved to this date, with \"Day60 is free to try.\" above the link (HQ, Dec 24).")
    # HQ, Dec 24: LI-PH is retired; these three left their old dates and have no new one in this repo.
    ph = by["2026-w49-LI-PH"]
    ph["status"], ph["date"] = "replaced", ""
    ph["notes"] = "Retired (HQ, Dec 24). Never posted."
    for i in ("2026-w49-IG-PH", "2026-w49-FB-PH", "2027-w02-LI-jan12"):
        by[i]["date"] = ""
        by[i]["notes"] = "\n".join(l for l in by[i]["notes"].split("\n") if "Jan 19" not in l and "HELD until" not in l) + (
            "\nUNDATED (HQ, Dec 24): no date in this repo. Doesn't load from here.")
