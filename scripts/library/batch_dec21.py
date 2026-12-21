"""Free mode (HQ, Mon Dec 21): paid mode isn't set for Jan 11 (freeSprintsEndOn cleared Dec 16; Philip picks the launch
date), so no price words anywhere public. HQ approved Social's fixes the same day: the price lines came out of four posts
(text in posts.md), and two price posts are HELD until the launch date rather than retired."""

FIXED = ["2027-w02-LI-jan12", "2026-w49-FB-PH", "2026-w49-IG-PH", "2027-w01-LI-moltsets", "2026-w49-LI-PH"]
HELD = ["2027-w03-LI-onejob", "2027-w04-LI-resprint"]
HELD_NOTE = "HELD until the launch date (HQ, Dec 21): paid mode isn't set; Philip picks the date. Not retired. Doesn't load."


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in FIXED:
        by[i]["notes"] += ("\nFree mode (HQ, Dec 21): the price line came out (HQ approved Social's fix). "
                           "HQ edits the Post Library row to match.")
    for i in HELD:
        assert by[i]["status"] == "draft", i
        by[i]["notes"] += "\n" + HELD_NOTE
