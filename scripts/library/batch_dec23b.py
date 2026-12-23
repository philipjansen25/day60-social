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


# HQ scheduled the Dec 23 SCHEDULE (214903f) the same evening and approved both drafts; Social read Buffer back
# (list_posts, Dec 23): all seven match, with HQ's new last line in IG-question.
BUFFER = {
    f"{W}-IG-ooo": "6b2c4bbfee91708c6ed864c1", f"{W}-FB-ooo": "6b2c4d55cf4001168b3a4e5a",
    f"{W}-IG-question": "6b2c4d5f3503cc1080d0fdce", f"{W}-FB-lastcall": "6b2c4d6aee91708c6ed8d707",
    f"{W}-IG-yearlist": "6b2c4d742880381f191ad495", f"{W}-IG-lastcall": "6b2c4d7bf4651c6202bc15c0",
    f"{W}-FB-newyear": "6b2c4d86ee91708c6ed8dbbd",
}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, bid in BUFFER.items():
        by[i]["postedVia"] = "buffer"
        by[i]["notes"] += f"\nIn Buffer: scheduled by HQ from the Dec 23 SCHEDULE, post {bid}."
    by[f"{W}-IG-question"]["notes"] += "\nLast line changed by HQ in Buffer (Dec 23): \"Day60 starts with one job link.\""
    for p, after in (("LI-stopdate", "Dec 25"), ("LI-fouremails", "Dec 27")):
        e = by[f"{W}-{p}"]
        e["status"] = "approved"
        e["notes"] += f"\nApproved by HQ as written (Dec 23). Not in Buffer yet: HQ loads it after the {after} post goes out."
