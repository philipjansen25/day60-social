"""Sun Dec 20 top-up (Social): one pipeline draft for Sun Dec 27 (nothing approved for that pipeline day). Text from the
Dec 20 section of 2026-12/wk52/posts.md byte for byte."""
import notes
from batch_dec6 import LI_N

DRAFT = "Drafted by Social (Sun Dec 20 top-up), for HQ's approval."
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4).", "No company named, so no tags.",
       "The quoted weak line is illustrative."]
W = "2026-w52"
NEW = [("LI-secondtouch", "2026-12-27", "11:14", "Write the follow-up first")]
NOTES_D20 = {f"{W}-{p}": LI_N + P_N + [DRAFT] for (p, d, t, ti) in NEW}
LATER = set(NOTES_D20)


def specs(entry, one):
    notes.NOTES.update(NOTES_D20)
    out = []
    for (p, d, t, ti) in NEW:
        e = entry(W, p, channel="linkedin", date=d, time=t, title=ti, format="text", status="draft")
        e["topic"] = "pipeline"
        assert "http" not in e["text"] and "Day60" not in e["text"], p
        out.append(e)
    return out
