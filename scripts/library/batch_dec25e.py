"""Phil, Dec 25, via HQ: Instagram before 3 PM CT, and nothing on any channel at 6 PM or later (playbook 5).
BUFFER: HQ moved these in Buffer, times only; read back by Social. DRAFTS: not in Buffer yet."""
BUFFER = {
    "2026-w53-IG-question": "13:34",
    "2027-w02-IG-process": "14:08",
    "2027-w03-IG-newname": "13:42",
    "2027-w04-IG-process-google": "09:47",
    "2027-w10-IG-process-onepage": "11:04",
    "2026-w52-IG-christmas": "14:07",
    "2026-w52-IG-returns": "10:31",
    "2026-w52-IG-threejobs": "10:24",
    "2026-w53-IG-ooo": "11:31",
    "2026-w53-IG-newyear": "10:49",
    "2026-w53-IG-five": "09:13",
    "2026-w53-IG-readline": "10:42",
    "2027-w01-IG-instead": "14:36",
    "2026-w51-IG-bullet": "11:29",
    "2027-w01-IG-howreel": "13:04",
    "2026-w49-IG-stronger": "09:16",
    "2027-w02-IG-yourself": "09:03",
    "2027-w03-IG-oneask": "10:03",
    "2027-w03-IG-outloud": "09:52",
    "2027-w03-IG-nonumbers": "10:02",
    "2027-w03-IG-resumereel": "09:32",
    "2027-w04-IG-piles": "14:06",
    "2026-w47-IG-redpen-r2": "13:29",
}
DRAFTS = {
    "2027-w03-IG-onfile": "13:22",
    "2027-w02-IG-problems": "11:08",
    "2027-w06-IG-process-day2": "10:37",
    "2027-w07-IG-process-board": "12:52",
    "2027-w05-IG-process-keepnotes": "14:57",
}


def record(SPECS):
    seen = set()
    for r in SPECS:
        if r["id"] in BUFFER:
            r["time"] = BUFFER[r["id"]]
            r["notes"] += "\nTime moved earlier by HQ in Buffer (Phil's rule, Dec 25); same post, same words."
            seen.add(r["id"])
        elif r["id"] in DRAFTS:
            r["time"] = DRAFTS[r["id"]]
            r["notes"] += "\nTime now before 3 PM (Phil's rule, Dec 25)."
            seen.add(r["id"])
    missing = (set(BUFFER) | set(DRAFTS)) - seen
    assert not missing, missing
