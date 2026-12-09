"""Wed Dec 9 top-up (Social): two new variants of last week's best Day60 post (HQ, Dec 4). Best Day60 post Dec 2 to 8
by Buffer's numbers: LinkedIn Tue Dec 8, Phil's story (2026-w48-LI-story). Text from the Dec 9 sections of
2027-01/wk01/posts.md byte for byte."""
import notes
from batch_dec6 import IG_N, FB_N, LI_N

DRAFT = "Drafted by Social (Wed Dec 9 top-up), for HQ's approval."
SLUG = "utm_content slug (HQ, Dec 4): {}."
VAR = ("Variant {} of 2 of last week's best Day60 post (HQ, Dec 4): LinkedIn Tue Dec 8, Phil's story, \"ClickUp had an "
       "opening for a Sales Development Manager.\" (5,309 reach, 8,135 impressions, 17 reactions, 2 comments; Buffer, read Dec 9).")
FACTS = "The story's facts are LI-story's founder.ts lines, word for word; nothing added. No year, no result numbers."
DATED = "Names the launch date, Mon Jan 11; the two dated lines are HQ's, word for word; utm_campaign=3aday."
CARD = "2027-01/wk01/t04_variant_plan_cobalt.png"

NEW = [  # week, pid, channel, date, time, title, format, file, slug, extra notes
    ("2027-w01", "IG-varplan", "instagram", "2027-01-05", "15:41", "A 13-page plan got the job", "image", CARD, None,
     IG_N + [VAR.format(1) + " New picture and first line.", FACTS, DATED.replace("; utm_campaign=3aday", "")]),
    ("2027-w01", "FB-varplan", "facebook", "2027-01-06", "09:17", "A 13-page plan got the job", "image", CARD, "fb-0106-plan",
     FB_N + [VAR.format(1) + " The Facebook copy of IG-varplan.", FACTS, DATED]),
    ("2027-w01", "LI-planpipe", "linkedin", "2027-01-06", "10:59", "Bring a plan, not a pitch", "text", None, None,
     LI_N + [VAR.format(2) + " New first line, told as a pipeline lesson for a Wednesday pipeline slot.", FACTS,
             "Pipeline lane: no link and no Day60. Tag: ClickUp (verified)."]),
]
NOTES_D9 = {f"{w}-{p}": n + [DRAFT] + ([SLUG.format(s)] if s else []) for (w, p, c, d, t, ti, f, fl, s, n) in NEW}
LATER = set(NOTES_D9)


def specs(entry, one):
    notes.NOTES.update(NOTES_D9)
    out = []
    for (w, p, c, d, t, ti, f, fl, s, n) in NEW:
        kw = dict(channel=c, date=d, time=t, title=ti, format=f, status="draft")
        if fl:
            kw["files"] = one(w, p, fl)
        e = entry(w, p, **kw)
        if s:
            assert f"utm_content={s}" in e["text"], (p, s)
            e["utm_content"] = s
        if p == "LI-planpipe":
            e["topic"] = "pipeline"
        out.append(e)
    return out
