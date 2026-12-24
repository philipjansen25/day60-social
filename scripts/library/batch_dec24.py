"""Dec 24: no time claims, nothing that sounds quick (Philip, Dec 24, via HQ; playbook section 1).
HQ changed three posts in Buffer the same day; Social read them back and the text in posts.md matches."""
RULE = "No time claims (Philip, Dec 24, via HQ): "
CHANGED = {
    "2026-w53-FB-yearlist": "\"a ten-minute job\" is now \"one job\". HQ edited it in Buffer; read back, matches.",
    "2026-w53-IG-yearlist": "\"Ten minutes now saves an hour\" is out. HQ edited it in Buffer; read back, matches.",
    "2027-w01-LI-sdr": "\"for an hour\" and \"That's the hour\" are out. HQ edited it in Buffer; read back, matches.",
    "2027-w01-LIP-firsthour": "title and first line are now \"The first steps of a sprint\" (HQ).",
}
TITLES = {"2026-w52-LI-threejobs": "One job, done well", "2027-w01-LI-sdr": "My old job", "2027-w01-LIP-firsthour": "The first steps of a sprint",
          "2027-w02-LI-45min": "A sprint day, step by step"}

# HQ's answers, Dec 24
ANSWERS = {
    "2026-w52-LI-threejobs": "New title and text (HQ, Dec 24). HQ changed the Post Library; matches.",
    "2026-w52-LI-prep": "\"That's where your prep starts.\" (HQ, Dec 24). HQ changed the Post Library; matches.",
    "2026-w47-IG-resume-r2": "Trimmed to 5 slides (Dec 24): slide 6 dropped; the caption carries it.",
    "2026-w46-IG5-r2": "New caption (HQ, Dec 24): simple, never quick. Slide 1 keeps its line.",
    "2026-w50-LI-findhm": "\"Rather skip the digging?\" is out (HQ, Dec 24). HQ changed the Post Library; matches.",
    "2026-w53-LI-subject": "The example subject line lost \"Quick\" (HQ, Dec 24).",
    "2027-w01-IG-varplan": "\"You do need the homework\" (HQ, Dec 24). HQ edited it in Buffer; read back, matches.",
    "2027-w01-FB-varplan": "\"You do need the homework\" (HQ, Dec 24). HQ edited it in Buffer; read back, matches.",
}
OF5 = {
    "2026-w47-IG-resume-r2": ["2026-11/wk47/p02_resume_builder_1_lime_safe.png"]
                             + [f"2026-11/wk47/p02_resume_builder_{k}_of5_safe.png" for k in (2, 3, 4, 5)],
    "2026-w46-IG5-r2": [f"2026-11/wk46/p14_ext_steps_{k}_of5_safe.png" for k in ("1_mint", 2, 3, 4, 5)],
    "2026-w47-IG-firstjob-r2": ["2026-11/wk47/p05_first_job_1_lime_safe.png"]
                               + [f"2026-11/wk47/p05_first_job_{k}_of5_safe.png" for k in (2, 3, 4, 5)],
}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, why in CHANGED.items():
        by[i]["notes"] += "\n" + RULE + why
    for i, t in TITLES.items():
        by[i]["title"] = t
    for i, why in ANSWERS.items():
        by[i]["notes"] += "\n" + why
    by["2026-w47-IG-resume-r2"]["files"] = by["2026-w47-IG-resume-r2"]["files"][:5]
    for i, names in OF5.items():
        for f, name in zip(by[i]["files"], names, strict=True):
            f["path"] = name
        by[i]["notes"] += "\nSlides renumbered to 5 (Dec 24): new _of5_safe files, same words and art."
    e = by["2027-w02-LI-45min"]
    e["status"] = "replaced"
    e["notes"] += "\n" + RULE + ("retired by HQ, Dec 24. The rewrite is a spare for an empty April slot; "
                                     "Phil approves it before it comes back. Link tag: 2027-w02-LI-sprintday.")
