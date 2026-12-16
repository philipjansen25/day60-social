"""Wed Dec 16 top-up (Social): one pipeline draft for Wed Dec 23 (nothing approved for that pipeline day). Text from the
Dec 16 section of 2026-12/wk52/posts.md byte for byte."""
import notes
from batch_dec6 import LI_N

DRAFT = "Drafted by Social (Wed Dec 16 top-up), for HQ's approval."
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4).", "No company named, so no tags."]
W = "2026-w52"
NEW = [("LI-holidaylist", "2026-12-23", "10:43", "Build January's list in December")]
NOTES_D16 = {f"{W}-{p}": LI_N + P_N + [DRAFT] for (p, d, t, ti) in NEW}
LATER = set(NOTES_D16)


def specs(entry, one):
    notes.NOTES.update(NOTES_D16)
    out = []
    for (p, d, t, ti) in NEW:
        e = entry(W, p, channel="linkedin", date=d, time=t, title=ti, format="text", status="draft")
        e["topic"] = "pipeline"
        assert "http" not in e["text"] and "Day60" not in e["text"], p
        out.append(e)
    return out


# HQ scheduled the Dec 16 SCHEDULE (3273306) the same evening; Social read Buffer back (list_posts): all five match.
BUFFER = {"2026-w52-FB-table": "6b230fc29d055cc19da5c185", "2026-w52-IG-recipe": "6b230fc55124c03760e64e9f",
          "2026-w52-IG-table": "6b230fc79cdc00899a5c6b58", "2026-w52-FB-recipe": "6b230fc99cdc00899a5c6b9f",
          "2026-w52-LI-holidaylist": "6b230fd15124c03760e65179"}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    e = by["2026-w52-LI-holidaylist"]
    e["status"] = "approved"
    e["notes"] += "\nApproved by HQ as written (Dec 16): one sharp contrast, no link, no Day60, ends on a statement."
    for i, bid in BUFFER.items():
        by[i]["postedVia"] = "buffer"
        by[i]["notes"] += f"\nIn Buffer: scheduled by HQ from the Dec 16 SCHEDULE, post {bid}."
