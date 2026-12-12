"""The $3-a-day push (HQ, Mon Nov 30, from Philip's new prices: $179 sprint, $59 re-sprint from the paid launch).
Dates moved one week (Philip via HQ, Dec 1): paid launch Tue Jan 12, Product Hunt Tue Jan 19.
Then (Philip via HQ, Dec 2): paid launch Mon Jan 11; LinkedIn's launch post stays Tue Jan 12 (Monday is an H day).

Drafts for HQ to review by Fri Dec 11, in the library only, not Buffer. Text comes from the "$3-a-day push" sections of
2027-01/wk01 to wk04 posts.md byte for byte (entry() reads it); the art from 2027-01/wk01/build_3aday.py.

gen.py calls specs(entry, one) with the other batches, and apply(SPECS) last, after the notes are joined."""
import os, re
import notes

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = "2027-01/wk01"
DRAFT = "Draft for HQ (Social, Nov 30): the $3-a-day push. HQ reviews by Fri Dec 11. Library only, not Buffer, until HQ approves."
RULES = ('The line: "60 days. Under $3 a day." Every getday60.com link carries utm_campaign=3aday, with the post id as '
         'utm_content (HQ, Nov 30). No price comparisons and no coffee lines.')
FREE1 = "[VERIFY] One job free with no card after Jan 11 is decision 5 in the paid launch plan (HQ's pick, on at 1 job)."
LI_N = ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a text post.",
        "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).",
        'Tag Day60: the first "Day60" in the text, page 144030699 (Philip, Nov 26; linkedin-company-ids.md).',
        "Inside 8 AM to 12:59 PM CT (Philip, Nov 24). Day60 lane: Tue and Fri (Philip, Nov 27)."]
IG_CAR = ["Publishes through Buffer, automatically, on Instagram as a carousel at 1080x1350 (no expand step).",
          "Images go up in the listed order, each with its alt text.", "No link in the caption; the bio link stays as it is."]
FB_CAR = ["Publishes through Buffer, automatically, as the Day60 Facebook Page, as a carousel.",
          "Images go up in the listed order, each with its alt text.", "The link stays in the text, as written.",
          "Slide 6 is the Facebook copy: it names getday60.com instead of \"Link in bio\"."]
IG_REEL = ["Publishes through Buffer, automatically, on Instagram as a Reel (1080x1920) with its cover.",
           "No link in the caption; the bio link stays as it is.",
           "Cover-first already: scene 1 (the cover) holds for 3 s, so Buffer's thumbnailOffset 500 picks it.",
           "Before Buffer: a Reel goes in only once HQ says yes to it (playbook §5)."]
FB_REEL = ["Publishes through Buffer, automatically, as the Day60 Facebook Page, as a Reel (1080x1920).",
           "The link stays in the text, as written.", "Before Buffer: a Reel goes in only once HQ says yes to it (playbook §5)."]
AFTER = ("Launch lanes (HQ, Dec 2): Jan 12, 15, 22, 26, 29 and Feb 2 on LinkedIn; Jan 19 is Product Hunt. "
         "The benched posts sit after them (batch_w49lanes.py).")

NOTES_3A = {
    "2027-w01-LI-charging": LI_N + [DRAFT, RULES, "LinkedIn's launch post, Tue Jan 12. The paid launch is Mon Jan 11 (Philip via HQ, Dec 2; it was Tue Jan 12, and Tue Jan 5 before that), but Monday is an H day on LinkedIn (Philip, Nov 27), so the text says \"As of January 11\", not \"from today\" (HQ, Dec 2).",
                                    "Goes out only after Phil tells HQ \"paid is live\". Phil's two or three sentences on why Day60 "
                                    "starts charging go after \"One time, no subscription.\"; without them this text is the fallback.", FREE1],
    "2027-w01-LI-buys": LI_N + [DRAFT, RULES, "The text version of the \"What under $3 a day buys\" carousel. Follow-ups in playbook §1's words."],
    "2027-w02-LI-45min": LI_N + [DRAFT, RULES, "\"Under 45 minutes a day\" is the site's own line (paid launch plan)."],
    "2027-w03-LI-math": LI_N + [DRAFT, RULES, AFTER],
    "2027-w03-LI-onejob": LI_N + [DRAFT, RULES, AFTER, FREE1],
    "2027-w04-LI-resprint": LI_N + [DRAFT, RULES, AFTER, "[VERIFY] Free sprinters can buy the $59 re-sprint once #1135 is live (plan: by Dec 14)."],
    "2027-w01-IG-startfree": IG_CAR + [DRAFT, RULES, "Last call, Sun Jan 10, the day before the paid launch (HQ, Dec 2). Uses only HQ's two Dec 15 to Jan 10 lines. If the switch moves, this post moves or comes out."],
    "2027-w01-FB-startfree": FB_CAR + [DRAFT, RULES, "Same slides as IG-startfree. Last call, Sun Jan 10 (HQ, Dec 2). If the switch moves, this post moves or comes out."],
    "2027-w01-IG-buys": IG_CAR + [DRAFT, RULES, "Launch day, Mon Jan 11 (Philip via HQ, Dec 2).", FREE1],
    "2027-w01-FB-buys": FB_CAR + [DRAFT, RULES, "Same slides as IG-buys. Launch day, Mon Jan 11 (Philip via HQ, Dec 2).", FREE1],
    "2027-w01-IG-reel": IG_REEL + [DRAFT, RULES, "The vertical cut of IG-buys (HQ, Nov 30). Mint cover, so the grid doesn't run lime two days in a row. "
                                   "TikTok gets the same MP4 when HQ says TikTok is connected.", FREE1],
    "2027-w01-FB-reel": FB_REEL + [DRAFT, RULES, "Same video as IG-reel.", FREE1],
    "2027-w01-IG-45min": IG_CAR + [DRAFT, RULES, FREE1],
    "2027-w01-FB-45min": FB_CAR + [DRAFT, RULES, "Same slides as IG-45min.", FREE1],
}


def _section(folder, pid):
    pid = pid.split("-", 2)[2] if re.match(r"\d{4}-w\d\d-", pid) else pid
    lines = open(os.path.join(ROOT, folder, "posts.md")).read().split("\n")
    for i, l in enumerate(lines):
        if l.startswith("### ") and l[4:].split(" · ")[0] == pid:
            j = i + 1
            while j < len(lines) and not lines[j].startswith(("### ", "## ")):
                j += 1
            return lines[i:j]
    raise KeyError(pid)


def _bullet(sec, prefix):
    return next(l[2 + len(prefix):].strip() for l in sec if l.startswith("- " + prefix))


def _alts(pid):
    raw = _bullet(_section(F, pid), "Alt text (per slide):")
    return [re.sub(r'^\d+ "(.*)"$', r"\1", a.strip()) for a in raw.split(" · ")]


def _car(pid, stem):
    alts = _alts(pid)
    assert len(alts) == 6, pid
    fb = pid.split("-")[2] == "FB"
    v2 = lambda k: ("_v2" if (stem, k) in (("p02_buys", 2), ("p02_buys", 5))  # HQ, Dec 1: "when Day60 can find one"; Dec 12: "About 3 new jobs a week."
                   else "_v3" if (stem, k) in (("p01_startfree", 1), ("p01_startfree", 5), ("p01_startfree", 6))  # Dec 2: January 11
                   else "")
    return [{"path": f"{F}/{stem}_{k}{'_fb' if fb and k == 6 else ''}{v2(k)}.png", "alt": alts[k - 1]} for k in range(1, 7)]


def _reel(pid):
    alt = _bullet(_section(F, pid), "Alt text (cover):")
    files = [{"path": f"{F}/p03_buys_reel_v3.mp4", "alt": ""}]  # v2 (HQ, Dec 1): "when Day60 can find one" in scene 2; v3 (HQ, Dec 12): scene 5 "About 3 new jobs a week."
    return files + ([{"path": f"{F}/p03_buys_reel_cover.png", "alt": alt}] if "-IG-" in pid else [])


def specs(entry, one):
    notes.NOTES.update(NOTES_3A)
    d = dict(status="draft")
    li = lambda w, pid, date, time, title: entry(w, pid, channel="linkedin", date=date, time=time, title=title, format="text", **d)
    car = lambda ch, pid, date, time, title, stem: entry("2027-w01", pid, channel=ch, date=date, time=time, title=title,
                                                         format="carousel", files=_car(f"2027-w01-{pid}", stem), **d)
    reel = lambda ch, pid, time: entry("2027-w01", pid, channel=ch, date="2027-01-13", time=time, title="Under $3 a day, Reel cut",
                                       format="video", files=_reel(f"2027-w01-{pid}"), **d)
    return [
        li("2027-w01", "LI-charging", "2027-01-12", "11:32", "A sprint is now $179"),
        li("2027-w01", "LI-buys", "2027-01-15", "12:22", "What under $3 a day buys"),
        li("2027-w02", "LI-45min", "2027-01-22", "12:43", "Where the 45 minutes go"),
        li("2027-w03", "LI-math", "2027-01-26", "09:01", "Under $3 a day"),
        li("2027-w03", "LI-onejob", "2027-01-29", "12:37", "Prove it on one job"),
        li("2027-w04", "LI-resprint", "2027-02-02", "12:43", "Re-sprint: under $1 a day"),
        car("instagram", "IG-startfree", "2027-01-10", "19:41", "Free sprints end January 11", "p01_startfree"),
        car("facebook", "FB-startfree", "2027-01-10", "22:22", "Free sprints end January 11", "p01_startfree"),
        car("instagram", "IG-buys", "2027-01-11", "15:12", "What under $3 a day buys", "p02_buys"),
        car("facebook", "FB-buys", "2027-01-11", "08:06", "What under $3 a day buys", "p02_buys"),
        reel("instagram", "IG-reel", "15:52"),
        reel("facebook", "FB-reel", "08:23"),
        car("instagram", "IG-45min", "2027-01-15", "22:56", "45 minutes a day", "p04_45min"),
        car("facebook", "FB-45min", "2027-01-15", "08:54", "45 minutes a day", "p04_45min"),
    ]


DATED = ["2026-w51-LI-firstline", "2026-w47-IG-firstjob-r2", "2026-w51-IG-phonetest", "2026-w51-FB-touches",
         "2026-w51-FB-phonetest", "2026-w52-IG-threejobs", "2026-w52-FB-threejobs", "2026-w53-IG-question",
         "2026-w53-IG-five", "2026-w53-FB-yearlist", "2026-w53-FB-question"]


def apply(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in DATED:
        by[i]["notes"] += ("\n$3-a-day push (HQ, Nov 30): the dated line now reads \"Free sprints end January 11. Start yours now and "
                           "keep all 60 days.\" and adds \"From January 11, a sprint is $179. Under $3 a day.\" (HQ's two lines for "
                           "Dec 15 to Jan 10; the date moved from January 5 to 12 on Dec 2, then to 11 the same day). The try link carries utm_campaign=3aday, the post id as utm_content. Re-approved as written by HQ (Nov 30).")
    for i in ("2026-w49-IG-PH", "2026-w49-FB-PH"):
        by[i]["notes"] += "\nNew price (HQ, Nov 30): \"$79\" became \"$179, one time. Under $3 a day.\""
    by["2026-w49-FB-PH"]["notes"] += " The try link carries utm_campaign=3aday, the post id as utm_content."
    by["2026-w49-LI-PH"]["notes"] += ("\nNew price (HQ, Nov 30): \"A 60-day sprint is $179, one time: under $3 a day.\" "
                                      "after \"You send every message.\" HQ said yes (Nov 30).")
    by["2026-w53-LI-nudge"]["notes"] += "\nNov 30: \"Free sprints end January 5. Start yours now.\" taken out; it's benched past Jan 5 (HQ: fine, Nov 30)."
    swap(SPECS)
    for i in ("2027-w01-IG-buys", "2027-w01-FB-buys"):
        by[i]["notes"] += '\nHQ, Dec 1: slide 2 is now p02_buys_2_v2.png: "A verified work email when Day60 can find one." (was "finds one"). The first file stays in the repo.'
    for i in ("2027-w01-IG-reel", "2027-w01-FB-reel"):
        by[i]["notes"] += '\nHQ, Dec 1: the video is now p03_buys_reel_v2.mp4: scene 2 says "when Day60 can find one" (was "finds one"). The cover didn\'t change. The first file stays in the repo.'
    PACE = ('\nHQ, Dec 12 (via Ads & Launch): Day60\'s pace is about three new target jobs a week (the site: "Start with three target jobs a week. Find more good ones? Add up to three a day."); '
            'never "a few jobs a day". ')
    for i in ("2027-w01-IG-buys", "2027-w01-FB-buys"):
        by[i]["notes"] += PACE + 'Slide 5 is now p02_buys_5_v2.png, "About 3 new jobs a week." (was "Up to 3 new jobs a day."); the text line changed the same way.'
    for i in ("2027-w01-IG-reel", "2027-w01-FB-reel"):
        by[i]["notes"] += PACE + 'The video is now p03_buys_reel_v3.mp4: scene 5 says "About 3 new jobs a week." The cover didn\'t change.'
    for i in ("2027-w01-LI-charging", "2027-w01-LI-buys", "2027-w03-LI-math"):
        by[i]["notes"] += PACE + 'The jobs line now says "about 3 new jobs a week" (Social, Dec 12).'


# HQ, Nov 30: images that said "Verified work email" on every person, "Meet the 4"/"Meet your 4", or (the red pen
# Reel) the accented spelling now point at new files; the old files stay in the repo. Approved by HQ once rendered and checked.
SWAP = {
    "2026-w49-IG-PH": {"product-hunt/ig_launch_day_safe.png": "product-hunt/ig_launch_day_v2_safe.png"},
    "2026-w49-FB-PH": {"product-hunt/ig_launch_day_safe.png": "product-hunt/ig_launch_day_v2_safe.png"},
    "2026-w51-FB-firstjob": {"2026-11/wk47/p05_first_job_3_safe.png": "2026-11/wk47/p05_first_job_3_v3_safe.png",
                             "2026-11/wk47/p05_first_job_4_safe.png": "2026-11/wk47/p05_first_job_4_v3_safe.png"},
    "2026-w47-IG-firstjob-r2": {"2026-11/wk47/p05_first_job_3_safe.png": "2026-11/wk47/p05_first_job_3_v3_safe.png",
                                "2026-11/wk47/p05_first_job_4_safe.png": "2026-11/wk47/p05_first_job_4_v3_safe.png"},
    "2026-w47-IG-redpen-r2": {"2026-11/wk47/p04_red_pen_reel_v2.mp4": "2026-11/wk47/p04_red_pen_reel_v3.mp4"},
}
ONEJOB_OLD = "Don't start with 50 jobs. Start with one: paste its link into Day60 and meet the 4 people closest to the hire."
ONEJOB_NEW = "Don't start with 50 jobs. Start with one: paste its link into Day60 and get the 4 people closest to the hire."
OLD_ALT = 'Step 2: Meet your 4 people: hiring manager, boss, internal champion, recruiter. A verified work email when Day60 finds one.'
NEW_ALT = 'Step 2: Get your 4 people: hiring manager, boss, internal champion, recruiter. A work email when Day60 can find one.'
WHY = {
    "2026-w49-IG-PH": "\"Message the 4 people closest to the hire.\" and \"Work email when Day60 can find one\" on each card (product-hunt/build.py ig_launch_day_v2_safe).",
    "2026-w51-FB-firstjob": "slide 3 says \"Get your 4 people.\" and each row \"Work email when Day60 can find one\"; slide 4 the same email line (2026-11/wk47/build_first_nov30.py).",
    "2026-w47-IG-redpen-r2": "the Reel rendered again from today's source: the example message says \"resume\", not the accented spelling v2 still showed (Philip, Nov 25).",
}
WHY["2026-w49-FB-PH"] = WHY["2026-w49-IG-PH"]
WHY["2026-w47-IG-firstjob-r2"] = WHY["2026-w51-FB-firstjob"]


def swap(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, m in SWAP.items():
        e = by[i]
        hit = 0
        for f in e["files"]:
            if f["path"] in m:
                f["path"] = m[f["path"]]; hit += 1
            elif f["path"] in m.values():  # FB-firstjob copies IG-firstjob-r2's files from library.json on disk
                hit += 1
            if f["alt"] == OLD_ALT:
                f["alt"] = NEW_ALT
        assert hit == len(m), (i, hit)
        e["notes"] += f"\nNew art (HQ, Nov 30; approved once rendered and checked): " + WHY[i] + " The old file stays in the repo."
    # HQ, Nov 30: "Meet" became "Get" in step 2 of both first-job captions and in the one-job Reel's cover alt; no other word.
    for i in ("2026-w51-FB-firstjob", "2026-w47-IG-firstjob-r2"):
        assert "2. Get the 4 people closest to the hire." in by[i]["text"], i
        by[i]["notes"] += '\nHQ, Nov 30: step 2 of the caption says "Get the 4 people", not "Meet" (approved; no other word changed).'
    oj = by["2026-w47-IG-onejob-r2"]
    assert oj["files"][1]["alt"] == ONEJOB_OLD, oj["files"][1]["alt"]
    oj["files"][1]["alt"] = ONEJOB_NEW
    oj["notes"] += '\nHQ, Nov 30: the cover alt says "get the 4 people", not "meet" (approved; no other word changed).'
