"""LinkedIn by weekday (Philip, Fri Nov 27, 1:30 PM CT, via HQ), verbatim:
"make sure that LinkedIn posts are about H on Monday and Thursday, Day60 on Tuesday and Friday, and genreating
pipeline best practices on Wednesday and Sunday." and "there should only be one post a day on each platform."

specs(entry, one): the five new H and pipeline drafts (text in 2026-11/wk49/posts.md).
apply(SPECS): runs last in gen.py. Re-dates the Day60 LinkedIn posts onto Tue/Fri, benches the ones that no
longer have a Day60 day in December, and retires the Sunday "plan your week" posts and the Christmas Eve post,
whose text only works on that day."""
import notes

W = "2026-w49"
LI_N = ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a text post.",
        "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).",
        "Inside 8 AM to 12:59 PM CT (Philip, Nov 24)."]
DRAFT = "Approved by HQ (Nov 27), for Philip's weekday rule; HQ moved the H posts' hashtags above the link so the link ends the post."
H_N = ["H day. Entirely professional, H's own words and facts only, from H's newsroom. The article link is the body's last line.",
       "No tags: no verified LinkedIn ID for H Company (its page returned 403 on Nov 27)."]
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4)."]

NOTES_LANES = {
    f"{W}-LI-firsthour": LI_N + P_N + [DRAFT],
    f"{W}-LI-H-hackathon": LI_N + H_N + [DRAFT, "Source: hcompany.ai newsroom, Nov 25 article, read Nov 27."],
    f"{W}-LI-threads": LI_N + P_N + [DRAFT],
    f"{W}-LI-H-aws": LI_N + H_N + [DRAFT, "Source: hcompany.ai newsroom, Nov 16 release, read Nov 27."],
    f"{W}-LI-nextstep": LI_N + P_N + [DRAFT],
}


def specs(entry, one):
    notes.NOTES.update(NOTES_LANES)
    out = []
    for pid, date, time, title, topic in [
        ("LI-firsthour", "2026-11-29", "08:44", "Protect Monday's first hour", "pipeline"),
        ("LI-H-hackathon", "2026-11-30", "11:14", "H x 42AI hackathon winners", "h"),
        ("LI-threads", "2026-12-02", "11:59", "Thread the account early", "pipeline"),
        ("LI-H-aws", "2026-12-03", "11:19", "H on AWS European Sovereign Cloud", "h"),
        ("LI-nextstep", "2026-12-06", "11:31", "Write the next step first", "pipeline"),
    ]:
        e = entry(W, pid, channel="linkedin", date=date, time=time, title=title, format="text", status="approved")
        e["topic"] = topic
        out.append(e)
    return out


RULE = "Philip's weekday rule (Nov 27): LinkedIn is H on Mon and Thu, Day60 on Tue and Fri, pipeline on Wed and Sun."
# Day60 posts re-dated onto a Tue or Fri in December.
MOVE = {
    "2026-w49-LI-glossary": ("2026-12-04", "08:11", "Moved from Mon Nov 30 to Fri Dec 4 (Buffer post moved Nov 27)."),
    "2026-w50-LI-findhm": ("2026-12-11", "09:44", "Moved from Thu Dec 10 to Fri Dec 11; keeps week 50's guide on LinkedIn."),
    "2026-w52-LI-party": ("2026-12-18", "08:44", "Moved from Wed Dec 23 to Fri Dec 18: holiday-party season, so it runs while it fits."),
    "2026-w53-LI-ooo": ("2026-12-29", "09:03", "Moved from Wed Dec 30 to Tue Dec 29: out-of-office week."),
}
# Evergreen Day60 posts with no December Tue/Fri left: benched on Tue/Fri slots after the paid launch window.
BENCH = {  # Dec 2: the launch lanes moved a week (LinkedIn Jan 12 to Feb 2) and LI-firstline takes Feb 5, so the bench starts Feb 9.
    # Dec 1: one more slot later; LI-firstline took Jan 29 (batch_thennow.py MOVES). Nov 30: the $3-a-day posts took Jan 19, 22, 26
    "2026-w49-LI-hiringside": ("2027-02-09", "10:18"), "2026-w49-LI-3touch": ("2027-02-12", "11:09"),
    "2026-w50-LI-ats": ("2027-02-16", "11:17"), "2026-w50-LI-asks": ("2027-02-19", "10:06"),
    "2026-w51-LI-person": ("2027-02-23", "09:48"), "2026-w51-LI-resume": ("2027-02-26", "12:02"),
    "2026-w51-LI-stages": ("2027-03-02", "09:39"), "2026-w52-LI-plainnote": ("2027-03-05", "09:46"),
    "2026-w53-LI-nudge": ("2027-03-09", "10:28"), "2026-w53-LI-subject": ("2027-03-12", "10:13"),
    "2026-w49-LI-target": ("2027-03-16", "09:33"), "2026-w50-LI-checker": ("2027-03-19", "08:01"),
    "2026-w51-LI-fourpeople": ("2027-03-23", "09:28"), "2026-w53-LI-extension": ("2027-03-26", "10:53"),
}
# Text written for one day that no longer has a Day60 slot: retired.
RETIRE = {
    "2026-w49-LI-monday": "Sunday plan post; Sunday is now pipeline. Pulled from Buffer Nov 27 (kept there as a draft, 6b0437de433e6368c8a8610c).",
    "2026-w49-LI-week": "Sunday plan post; Sunday is now pipeline.",
    "2026-w50-LI-week": "Sunday plan post; Sunday is now pipeline.",
    "2026-w51-LI-shortweek": "Sunday plan post; Sunday is now pipeline.",
    "2026-w52-LI-onename": "Sunday plan post; Sunday is now pipeline.",
    "2026-w53-LI-plan": "Sunday plan post; Sunday is now pipeline.",
    "2026-w52-LI-lastline": "Christmas Eve text; Thu Dec 24 is an H day.",
}


def apply(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, (d, t, why) in MOVE.items():
        by[i].update(date=d, time=t)
        by[i]["notes"] += f"\n{RULE} {why}"
    for i, (d, t) in BENCH.items():
        was = f'{by[i]["date"]} {by[i]["time"]}'
        by[i].update(date=d, time=t)
        by[i]["notes"] += (f"\n{RULE} BENCHED: was {was}; no December Tue/Fri left. Parked on a Tue/Fri after the "
                           "paid-launch window. Before it loads, check the wording for paid mode (no \"free sprint\"; "
                           "the dated \"Free sprints end\" line comes out). HQ may swap it in earlier.")
    for i, why in RETIRE.items():
        by[i]["status"] = "replaced"
        by[i]["notes"] += f"\n{RULE} RETIRED (Nov 27): {why}"
    # Scheduled in Buffer by HQ at 20:02Z Nov 27 (Social's Buffer writes are paused, HQ Nov 27).
    for i, bid in {"2026-w49-LI-firsthour": "6b09e1de71e8cc12a6c76f18", "2026-w49-LI-H-hackathon": "6b09e1f32ea34800c28e4cc1",
                   "2026-w49-LI-threads": "6b09e1f62ea34800c28e4ef4", "2026-w49-LI-H-aws": "6b09e1fa277f27038a350874",
                   "2026-w49-LI-nextstep": "6b09e1fd585cafb820d9d733"}.items():
        if i in by:
            by[i]["postedVia"] = "buffer"
            by[i]["notes"] += f"\nIn Buffer: scheduled by HQ Nov 27, 20:02Z, post {bid}."
    # Sunday top-up Nov 29: scheduled in Buffer by HQ from Social's SCHEDULE message.
    for i, bid in {"2026-w49-FB-checker": "6b0cb2437409e3e862bf4777", "2026-w49-FB-attach": "6b0cb24dccd88670283c51d3",
                   "2026-w49-IG-review": "6b0cb25029c771e720e83449", "2026-w49-IG-attach": "6b0cb25329c771e720e8349f",
                   "2026-w49-FB-stronger": "6b0cb257f3fb620256777bb5", "2026-w49-FB-review": "6b0cb25accd88670283c557b",
                   "2026-w49-IG-stronger": "6b0cb25e3e3c740122f68747"}.items():
        if i in by:
            by[i]["postedVia"] = "buffer"
            by[i]["notes"] += f"\nIn Buffer: scheduled by HQ Nov 29 (Sunday top-up), post {bid}."
    # Wednesday top-up Dec 2: scheduled in Buffer by HQ at 15:54-15:57Z Dec 3 from Social's SCHEDULE message (6111e29).
    for i, bid in {"2026-w50-LI-H-renew": "6b1190c9a755999dbefcfd63", "2026-w50-FB-resume": "6b119101a755999dbefd26ff",
                   "2026-w47-IG-four-r2": "6b1191050b6844dfee22f188", "2026-w48-LI-story": "6b119108a755999dbefd2a47",
                   "2026-w50-FB-extsteps": "6b11910b1f076fa3d5d37ba3", "2026-w50-IG-tailor": "6b11910e5e5ebff5ecfca8a4",
                   "2026-w50-LI-research": "6b119117aab5fe0e62142c6b", "2026-w50-FB-tailor": "6b11911a1f076fa3d5d3813a",
                   "2026-w50-IG-rounds": "6b11911e0b6844dfee22fc25", "2026-w50-LI-H-ciso": "6b119122aab5fe0e621437e2",
                   "2026-w50-FB-rounds": "6b119125aab5fe0e6214395b", "2026-w46-IG5-r2": "6b1191340b6844dfee231460",
                   "2026-w50-FB-firstline": "6b1191381f076fa3d5d391aa", "2026-w50-IG-keywords": "6b11913c0b6844dfee231639",
                   "2026-w50-LI-reasons": "6b11913eaab5fe0e621441a0"}.items():
        if i in by:
            by[i]["postedVia"] = "buffer"
            by[i]["notes"] += f"\nIn Buffer: scheduled by HQ Dec 3 (Wednesday Dec 2 top-up), post {bid}."
    if "2026-w48-FB-onelink" in by:
        by["2026-w48-FB-onelink"]["notes"] += ("\nEmail promise fixed (HQ, Nov 27): \"Each comes with a short note in your voice, and a verified "
                                               "work email when Day60 finds one. Tick checks every draft.\" HQ saved it to Buffer post 6b0430c3433e6368c8a53c50.")
    for i in ("2026-w49-LI-3touch", "2026-w49-LI-monday"):
        if i in by:
            by[i]["postedVia"] = ""  # pulled from Buffer to a Buffer draft Nov 27; not in the queue
    if "2026-w49-LI-3touch" in by:
        by["2026-w49-LI-3touch"]["notes"] += "\nPulled from Buffer Nov 27 (kept there as a draft, 6b075f60b8e2338b8569eaf3)."
