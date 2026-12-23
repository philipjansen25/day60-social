"""Free mode (HQ, Mon Dec 21): paid mode isn't set for Jan 11 (freeSprintsEndOn cleared Dec 16; Philip picks the launch
date), so no price words anywhere public. HQ approved Social's fixes the same day: the price lines came out of four posts
(text in posts.md), and two price posts are HELD until the launch date rather than retired."""

FIXED = ["2027-w02-LI-jan12", "2026-w49-FB-PH", "2026-w49-IG-PH", "2027-w01-LI-moltsets", "2026-w49-LI-PH"]
HELD = ["2027-w03-LI-onejob", "2027-w04-LI-resprint"]
HELD_NOTE = "HELD until the launch date (HQ, Dec 21): paid mode isn't set; Philip picks the date. Not retired. Doesn't load."

PH_HELD = ["2026-w49-LI-PH", "2026-w49-IG-PH", "2026-w49-FB-PH"]
PH_NOTE = "HELD until the Product Hunt date (HQ, Dec 21): no date is set; Philip picks it. Jan 19 is a placeholder. Doesn't load."


# Buffer IDs of the 12 approved January posts; HQ loads them in date order as LinkedIn slots free. Add each as HQ sends it.
BUFFER = {"2026-w52-LI-neversends": "6b2a96f8b3666b0b01a3e892",
          "2027-w01-LI-newlist": "6b2c0db028a704705db9da8d"}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in FIXED:
        by[i]["notes"] += ("\nFree mode (HQ, Dec 21): the price line came out (HQ approved Social's fix). "
                           "HQ edits the Post Library row to match.")
    for i in HELD:
        assert by[i]["status"] == "draft", i
        by[i]["notes"] += "\n" + HELD_NOTE
    by["2027-w02-LI-jan12"]["notes"] += "\nHELD until the launch date (HQ, Dec 21): waits for the paid switch. Doesn't load."
    for i, bid in BUFFER.items():
        by[i]["postedVia"] = "buffer"
        by[i]["notes"] += f"\nIn Buffer: scheduled by HQ, post {bid}."
    for i in PH_HELD:
        by[i]["notes"] += "\n" + PH_NOTE


# Duet January picks (Social, Dec 21; review in 2027-01/duet-review/review.md). Philip said yes (Dec 21, via HQ): while a
# lane has nothing new, a Day60 post can fill an empty H day; H takes its day back once it publishes something new.
import notes
from batch_dec6 import LI_N

W = "2026-w52"
PICKS = [("LI-neversends", "2027-01-07", "10:19", "Day60 will never send for you", "fill"),
         ("LI-threejobs", "2027-01-11", "11:47", "Three jobs today", "fill"),
         ("LI-200chars", "2027-01-14", "09:38", "A connection note in 200 characters", "fill"),
         ("LI-scoreboard", "2027-01-17", "11:31", "Count conversations, not activity", "pipeline"),
         ("LI-earlycareer", "2027-01-18", "10:52", "Early career: skip the posting", "fill"),
         ("LI-filters", "2027-01-20", "10:37", "Three filters before the first touch", "pipeline"),
         ("LI-nopremium", "2027-01-21", "11:16", "No Premium needed", "fill"),
         ("LI-fourdrafts", "2027-01-24", "11:06", "Four drafts of a cold email", "pipeline"),
         ("LI-translate", "2027-01-25", "09:44", "Translate your military experience", "fill"),
         ("LI-answerno", "2027-01-28", "10:09", "Answer the no", "fill"),
         ("LI-thankyou", "2027-01-29", "12:21", "One specific thank-you line", "day60"),
         ("LI-prep", "2027-02-02", "12:43", "Interview prep on one page", "day60")]
SRC = "From Philip's Claude Duet January drafts (HQ, Dec 21), reviewed and rewritten by Social; final set goes to Philip before Buffer."
LANE_N = {"fill": "Day60 fill (H lane empty): Philip, Dec 21, via HQ. H takes the day back if its newsroom publishes something new.",
          "pipeline": "Pipeline best practices day. No link and no Day60 (playbook §4).",
          "day60": "Day60 day."}
NOTES_PICKS = {f"{W}-{p}": LI_N + [LANE_N[k], SRC, "Draft for HQ (Social, Dec 21).",
                          "Approved by Philip (Dec 21, via HQ). HQ loads it into Buffer in date order as LinkedIn slots free."] for (p, d, t, ti, k) in PICKS}
LATER = set(NOTES_PICKS)


def specs(entry, one):
    notes.NOTES.update(NOTES_PICKS)
    out = []
    for (p, d, t, ti, k) in PICKS:
        e = entry(W, p, channel="linkedin", date=d, time=t, title=ti, format="text", status="approved")
        e["topic"] = "pipeline" if k == "pipeline" else "day60"
        if k == "pipeline":
            assert "http" not in e["text"] and "Day60" not in e["text"], p
        else:
            assert "Day60 is free to try." in e["text"], p
        out.append(e)
    return out
