"""Sun Dec 6 top-up (Social): HQ's Dec 4 growth calls (one utm_content slug per post, two variants of last week's
best Day60 post, the image test a/b/c), the first Facebook news hook (HQ, Dec 2) and LI-extension for Fri Dec 11
(HQ, Dec 3). Text from the Dec 6 sections of 2026-12/wk51 and 2027-01/wk01 posts.md byte for byte."""
import notes

IG_N = ["Publishes through Buffer, automatically, on Instagram at 1080x1350 (no expand step).",
        "The image goes up with its alt text.", "No link in the caption; the bio link stays as it is."]
FB_N = ["Publishes through Buffer, automatically, as the Day60 Facebook Page.",
        "The image goes up with its alt text.", "The link stays in the text, as written."]
LI_N = ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a text post.",
        "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).", "Inside 8 AM to 12:59 PM CT (Philip, Nov 24).",
        "Company tags: every company the post names, on its first mention, written as the page's exact name (Philip and HQ, Dec 2; linkedin-company-ids.md)."]
DRAFT = "Drafted by Social (Sun Dec 6 top-up), for HQ's approval."
SLUG = "utm_content slug (HQ, Dec 4): {}."
TEST = "image test ({}) (HQ, Dec 4)."
VAR = ("Variant {} of 2 of last week's best Day60 post (HQ, Dec 4): LinkedIn Tue Dec 1, \"They're right about the "
       "email.\" (706 reach, 1,037 impressions, 2 comments; Buffer, read Dec 6).")
GUIDE = "2026-12/wk51/t01_guide_headline.png"
DEMO = "2026-12/wk51/t02_demo_hiring_manager_circled.png"
VCARD = "2026-12/wk51/t03_variant_email_ink.png"

NEW = [  # week, pid, channel, date, time, title, format, file, slug, extra notes
    ("2026-w51", "FB-hook", "facebook", "2026-12-14", "19:02", "Gong's CISO on shadow AI", "text", None, "fb-1214-gong",
     FB_N[:1] + FB_N[2:] + ["news hook (HQ, Nov 27 and Dec 2): Gong's own blog, Dec 3, quote word for word; Gong's careers page links open roles (Dec 6). Text only, so no Facebook-only creative."]),
    ("2026-w51", "IG-guide", "instagram", "2026-12-15", "18:37", "Find the hiring manager first", "image", GUIDE, None, IG_N + [TEST.format("a")]),
    ("2026-w51", "FB-guide", "facebook", "2026-12-16", "08:34", "Find the hiring manager first", "image", GUIDE, "fb-1216-guide", FB_N + [TEST.format("a")]),
    ("2026-w51", "IG-varemail", "instagram", "2026-12-16", "12:14", "They're right about the email", "image", VCARD, None, IG_N + [VAR.format(1)]),
    ("2026-w51", "FB-varemail", "facebook", "2026-12-17", "08:32", "They're right about the email", "image", VCARD, "fb-1217-email", FB_N + [VAR.format(1)]),
    ("2026-w51", "IG-demo", "instagram", "2026-12-17", "07:23", "Know who to write to", "image", DEMO, None, IG_N + [TEST.format("b"), "\"Illustrative example\" is in the caption, not on the picture (HQ, Dec 4)."]),
    ("2026-w51", "FB-demo", "facebook", "2026-12-19", "21:26", "Know who to write to", "image", DEMO, "fb-1219-demo", FB_N + [TEST.format("b"), "\"Illustrative example\" is in the text, not on the picture (HQ, Dec 4)."]),
    ("2027-w01", "LI-varemail", "linkedin", "2027-01-05", "10:38", "Email who posted the job", "text", None, "li-0105-email",
     LI_N + [VAR.format(2), "Takes Tue Jan 5; LI-moltsets moves to Tue Mar 30 (Social's pick, Dec 6). Deel and Google named untagged (IDs pending).",
             "Names the launch date, Mon Jan 11; the two dated lines are HQ's, word for word; utm_campaign=3aday."]),
]
NOTES_D6 = {f"{w}-{p}": n + [DRAFT] + ([SLUG.format(s)] if s else []) for (w, p, c, d, t, ti, f, fl, s, n) in NEW}
LATER = set(NOTES_D6)

# Slugs on posts loaded from Dec 6 (approved posts going into Buffer today, and LI-extension).
SLUGS = {"2026-w50-FB-sticky": "fb-1212-sticky", "2026-w50-FB-keywords": "fb-1213-keywords",
         "2026-w51-FB-touches": "fb-1215-touches", "2026-w53-LI-extension": "li-1211-extension"}
SLUGS.update({f"{w}-{p}": s for (w, p, c, d, t, ti, f, fl, s, n) in NEW if s})

# Moves (Dec 6): LI-extension takes Fri Dec 11 (HQ, Dec 3); the image test and variant displace these to the bench.
MOVE = {
    "2026-w53-LI-extension": ("2026-12-11", "09:44", "PROPOSED for Fri Dec 11 (HQ, Dec 3), pending HQ's approval of the 1.2.0 text."),
    "2026-w50-LI-findhm": ("2027-03-26", "10:53", "MOVED Dec 6: LI-extension takes Fri Dec 11 (HQ, Dec 3); the first open LinkedIn Day60 day is Fri Mar 26."),
    "2027-w01-LI-moltsets": ("2027-03-30", "10:38", "MOVED Dec 6: LI-varemail takes Tue Jan 5 (Social's pick; HQ may reverse it). Before it loads, the dated lines come out (paid mode)."),
    "2026-w51-FB-firstjob": ("2027-01-04", "21:26", "MOVED Dec 6: the news hook takes Mon Dec 14 (HQ, Dec 2).\n9:26 PM, not 7:02 PM (HQ, Dec 24): 7:02 was 15 minutes after the Instagram post."),
    "2026-w51-IG-bullet": ("2027-02-03", "18:37", "BENCHED Dec 6: IG-guide (image test a) takes Tue Dec 15."),
    "2026-w51-FB-bullet": ("2027-02-03", "08:34", "BENCHED Dec 6: FB-guide (image test a) takes Wed Dec 16."),
    "2026-w51-IG-wordfile": ("2027-02-04", "12:14", "BENCHED Dec 6: IG-varemail (variant of the best post) takes Wed Dec 16."),
    "2026-w51-FB-wordfile": ("2027-02-04", "08:32", "BENCHED Dec 6: FB-varemail takes Thu Dec 17."),
    "2026-w47-IG-firstjob-r2": ("2027-02-05", "07:23", "BENCHED Dec 6: IG-demo (image test b) takes Thu Dec 17."),
    "2026-w51-FB-dearteam": ("2027-02-05", "21:26", "BENCHED Dec 6: FB-demo (image test b) takes Sat Dec 19."),
}


def specs(entry, one):
    notes.NOTES.update(NOTES_D6)
    out = []
    for (w, p, c, d, t, ti, f, fl, s, n) in NEW:
        kw = dict(channel=c, date=d, time=t, title=ti, format=f, status="draft")
        if fl:
            kw["files"] = one(w, p, fl)
        out.append(entry(w, p, **kw))
    return out


def apply(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, (d, t, why) in MOVE.items():
        by[i].update(date=d, time=t)
        by[i]["notes"] += f"\n{why}"
    for i, s in SLUGS.items():
        e = by[i]
        assert f"utm_content={s}" in e["text"], (i, s)
        e["utm_content"] = s
        if i not in NOTES_D6:
            e["notes"] += "\n" + SLUG.format(s)


# Sunday top-up Dec 6: scheduled in Buffer by HQ from Social's SCHEDULE (b7c7f76); IDs from HQ, Dec 7.
BUFFER = {"2026-w50-IG-firstline": "6b1686036a04f8c9505a6952", "2026-w50-FB-sticky": "6b16901c7112d89e68282e56",
          "2026-w50-FB-keywords": "6b1691b67fdb9995a0817c76", "2026-w50-IG-sticky": "6b1691ac0215682ff0b36dba",
          "2026-w51-LI-H-showcase": "6b1691c83564661f451d3c45", "2026-w51-FB-hook": "6b1691e9ab5936738010fe84",
          "2026-w46-IG4-r2": "6b1691c57fdb9995a081a617", "2026-w51-FB-touches": "6b1691dc3564661f451d58bc",
          "2026-w51-LI-instead": "6b1691df0215682ff0b3e1b6", "2026-w51-LI-H-samescreen": "6b1691e27efd394917f442e2",
          "2026-w53-LI-extension": "6b1691e67efd394917f44870"}
APPROVED_DEC6 = {"2026-w53-LI-extension", "2026-w51-FB-hook"}  # HQ approved both, Dec 7
APPROVED_WED = {"2026-w51-IG-guide", "2026-w51-FB-guide", "2026-w51-IG-varemail", "2026-w51-FB-varemail",
                "2026-w51-IG-demo", "2026-w51-FB-demo", "2027-w01-LI-varemail"}  # HQ approved as written, Dec 7; Wednesday's SCHEDULE


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, bid in BUFFER.items():
        e = by[i]
        if i in APPROVED_DEC6:
            e["status"] = "approved"
            e["notes"] += "\nApproved by HQ (Dec 7)."
        e["postedVia"] = "buffer"
        e["notes"] += f"\nIn Buffer: scheduled by HQ from the Dec 6 SCHEDULE (b7c7f76), post {bid}."
    for i in APPROVED_WED:
        by[i]["status"] = "approved"
        by[i]["notes"] += "\nApproved by HQ as written (Dec 7). Goes in Wednesday's SCHEDULE (Dec 9)."
