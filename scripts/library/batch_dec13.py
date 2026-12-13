"""Paid-launch plan, part b (due Sun Dec 13, 8 PM CT): the last two unwritten LinkedIn posts for Jan 4 to 15 on
Phil's profile, both pipeline days. Text from the Dec 13 section of 2027-01/wk01/posts.md byte for byte."""
import notes
from batch_dec6 import LI_N

DRAFT = "Drafted by Social (Sun Dec 13, paid-launch plan part b), for HQ's approval."
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4)."]
NEW = [  # pid, date, time, title, extra notes
    ("LI-newlist", "2027-01-10", "11:38", "A new list, not new words", ["Opens on a common mistake (HQ, Dec 10 brief)."]),
    ("LI-daybefore", "2027-01-13", "10:14", "The day before a first meeting",
     ["Humor post (about 1 in 4), ends on a question tied to one step (HQ, Dec 10 brief)."]),
]
NOTES_D13 = {f"2027-w01-{p}": LI_N + P_N + n + [DRAFT] for (p, d, t, ti, n) in NEW}
LATER = set(NOTES_D13)


def specs(entry, one):
    notes.NOTES.update(NOTES_D13)
    out = []
    for (p, d, t, ti, n) in NEW:
        e = entry("2027-w01", p, channel="linkedin", date=d, time=t, title=ti, format="text", status="draft")
        e["topic"] = "pipeline"
        assert "http" not in e["text"] and "Day60" not in e["text"], p
        out.append(e)
    return out


APPROVED = {"2027-w01-LI-newlist", "2027-w01-LI-daybefore"}  # HQ approved both as written, Dec 13


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in APPROVED:
        by[i]["status"] = "approved"
        by[i]["notes"] += "\nApproved by HQ as written (Dec 13); queue with the January set."
