"""Dec 24: no time claims, nothing that sounds quick (Philip, Dec 24, via HQ; playbook section 1).
HQ changed three posts in Buffer the same day; Social read them back and the text in posts.md matches."""
RULE = "No time claims (Philip, Dec 24, via HQ): "
CHANGED = {
    "2026-w53-FB-yearlist": "\"a ten-minute job\" is now \"one job\". HQ edited it in Buffer; read back, matches.",
    "2026-w53-IG-yearlist": "\"Ten minutes now saves an hour\" is out. HQ edited it in Buffer; read back, matches.",
    "2027-w01-LI-sdr": "\"for an hour\" and \"That's the hour\" are out. HQ edited it in Buffer; read back, matches.",
    "2027-w01-LIP-firsthour": "title and first line are now \"The first steps of a sprint\" (HQ).",
}
TITLES = {"2027-w01-LI-sdr": "Borrow my old job", "2027-w01-LIP-firsthour": "The first steps of a sprint",
          "2027-w02-LI-45min": "A sprint day, step by step"}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, why in CHANGED.items():
        by[i]["notes"] += "\n" + RULE + why
    for i, t in TITLES.items():
        by[i]["title"] = t
    e = by["2027-w02-LI-45min"]
    e["status"] = "replaced"
    e["notes"] += "\n" + RULE + ("retired by HQ, Dec 24. The rewrite is a spare for an empty April slot; "
                                     "Phil approves it before it comes back. Link tag: 2027-w02-LI-sprintday.")
