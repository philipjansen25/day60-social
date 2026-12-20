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


# HQ scheduled the Dec 20 SCHEDULE (67958aa) the same evening and approved LI-secondtouch; Social read Buffer back
# (list_posts, Dec 20): all eleven match, Day60 tags included.
BUFFER = {
    "2026-w52-FB-christmas": "6b2856fd544619e16041c860", "2026-w52-LI-christmas": "6b285701544619e16041ca67",
    "2026-w52-IG-christmas": "6b285703544619e16041cc1f", "2026-w52-IG-returns": "6b2857051ade8fa540ca9836",
    "2026-w52-FB-threejobs": "6b285710544619e16041d37c", "2026-w52-FB-returns": "6b2857131ade8fa540ca9c63",
    "2026-w52-LI-secondtouch": "6b28572b0a2e7b2b42a0238c", "2026-w52-IG-threejobs": "6b285717f2c012c1b78715a5",
    "2026-w53-FB-yearlist": "6b28571969ca630ae25603de", "2026-w53-LI-google": "6b285726544619e16041e551",
    "2026-w53-LI-newyear": "6b28572869ca630ae25611eb",
}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    e = by["2026-w52-LI-secondtouch"]
    e["status"] = "approved"
    e["notes"] += "\nApproved by HQ as written (Dec 20): ends on a statement, no link, no Day60."
    for i, bid in BUFFER.items():
        by[i]["postedVia"] = "buffer"
        by[i]["notes"] += f"\nIn Buffer: scheduled by HQ from the Dec 20 SCHEDULE, post {bid}."
    by["2026-w53-LI-google"]["notes"] += ("\nGoogle tag still pending (HQ wants it before Mon Dec 28; HQ adds it with edit_post at start 3, "
                                          "length 6). See linkedin-company-ids.md.")
