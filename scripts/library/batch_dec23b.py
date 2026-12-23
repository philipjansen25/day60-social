"""Wed Dec 23 top-up (Social): two pipeline drafts, Wed Dec 30 and Sun Jan 3 (nothing approved for those pipeline days).
Text from the Dec 23 section of 2026-12/wk53/posts.md byte for byte."""
import notes
from batch_dec6 import LI_N

W = "2026-w53"
DRAFT = "Drafted by Social (Wed Dec 23 top-up), for HQ's approval."
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4)."]
NEW = [("LI-stopdate", "2026-12-30", "10:47", "Decide where the follow-up ends"),
       ("LI-fouremails", "2027-01-03", "09:26", "Four emails your buyer gets tomorrow")]
NOTES_D23B = {
    f"{W}-LI-stopdate": LI_N + P_N + ["Facts: Philip, Dec 23, via HQ (playbook §1).",
                                      "Outreach and LivePerson run as plain text: no page IDs yet.", DRAFT],
    f"{W}-LI-fouremails": LI_N + P_N + ["humor.", "No company named, so no tags. The quoted lines are illustrative.", DRAFT],
}
LATER = set(NOTES_D23B)


def specs(entry, one):
    notes.NOTES.update(NOTES_D23B)
    out = []
    for (p, d, t, ti) in NEW:
        e = entry(W, p, channel="linkedin", date=d, time=t, title=ti, format="text", status="draft")
        e["topic"] = "pipeline"
        assert "http" not in e["text"] and "Day60" not in e["text"], p
        out.append(e)
    return out
