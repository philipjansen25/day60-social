"""Phil's yes to the social plan (Dec 24, via HQ): two Reels open on their covers; Day60 page posts get their own links."""
REELS = {
    "2026-w47-IG-onejob-r2": ("2026-11/wk47/p03_one_job_reel_v2.mp4", "2026-11/wk47/p03_one_job_reel_v2_cover.mp4"),
    "2026-w47-IG-redpen-r2": ("2026-11/wk47/p04_red_pen_reel_v3.mp4", "2026-11/wk47/p04_red_pen_reel_v3_cover.mp4"),
}
TIMES = {"2027-w01-LIP-noreply": "11:43", "2027-w01-LIP-firsthour": "08:57", "2027-w01-LIP-switch": "11:52"}
LINKS = "Page link (HQ, Dec 24): utm_campaign names the Page post, so its clicks never mix with Phil's profile."


def record(SPECS):
    by = {x["id"]: x for x in SPECS}
    for i, (old, new) in REELS.items():
        f = by[i]["files"][0]
        assert f["path"] == old, i
        f["path"] = new
        by[i]["notes"] += "\nApproved to run again (Phil, Dec 24, via HQ). The video's first second is the cover (cover-first video): thumbnailOffset 500."
    for p in SPECS:
        if p["channel"] == "linkedin-page" and p["status"] in ("draft", "approved"):
            p["notes"] += "\n" + LINKS
            if p["id"] in TIMES:
                p["time"] = TIMES[p["id"]]
