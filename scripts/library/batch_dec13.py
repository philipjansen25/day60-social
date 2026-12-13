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


# Dec 10 brief, CUT: no carousel over 5 slides; Facebook gets single cards (Social trims before they load, Dec 13).
KEEP = {  # post id: 1-based slides kept, and the note
    "2026-w46-IG4-r2": ([1, 2, 3, 4, 6], "Trimmed to 5 slides (slide 5 dropped). HQ applied it in Buffer on Dec 13, 11:27 AM CT, with uploaded assets."),
    "2026-w51-FB-touches": ([1], "Trimmed to its first card (Facebook single cards). HQ applied it in Buffer on Dec 13, 11:27 AM CT."),
    "2026-w48-IG-thanks-r2": ([1, 2, 3, 4, 6], "Trimmed to 5 slides (Dec 13): slide 5 (how to write it) dropped; the caption already says it."),
    "2026-w52-FB-thanks-holiday": ([1], "Trimmed to its first card (Dec 13); the line \"The slides show what to say to each.\" was cut to match. HQ to confirm the cut."),
    "2026-w51-FB-firstjob": ([1], "Trimmed to its first card (Dec 13); the text already lists the four steps."),
}


def apply(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, (keep, note) in KEEP.items():
        e = by[i]
        e["files"] = [e["files"][k - 1] for k in keep]
        if len(e["files"]) == 1 and e["format"] == "carousel":
            e["format"] = "image"
        e["notes"] += "\n" + note
