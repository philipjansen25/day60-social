"""Paid-launch plan, part b (due Sun Dec 13, 8 PM CT): the last two unwritten LinkedIn posts for Jan 4 to 15 on
Phil's profile, both pipeline days. Text from the Dec 13 section of 2027-01/wk01/posts.md byte for byte."""
import notes
from batch_dec6 import LI_N

DRAFT = "Drafted by Social (Sun Dec 13, paid-launch plan part b), for HQ's approval."
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4)."]
NEW = [  # pid, date, time, title, extra notes
    ("LI-newlist", "2027-01-10", "11:38", "A new list, not new words", ["Opens on a common mistake (HQ, Dec 10 brief)."]),
    ("LI-daybefore", "2027-01-13", "10:14", "The day before a first meeting",
     ["Humor post (about 1 in 4), ends on a question tied to one step (HQ, Dec 10 brief)."]),
]
NOTES_D13 = {f"2027-w01-{p}": LI_N + P_N + n + [DRAFT] for (p, d, t, ti, n) in NEW}
LATER = set(NOTES_D13)


def specs(entry, one):
    notes.NOTES.update(NOTES_D13)
    out = []
    for (p, d, t, ti, n) in NEW:
        e = entry("2027-w01", p, channel="linkedin", date=d, time=t, title=ti, format="text", status="draft")
        e["topic"] = "pipeline"
        assert "http" not in e["text"] and "Day60" not in e["text"], p
        out.append(e)
    return out + specs_own(entry) + specs_founder(entry) + specs_jan12(entry)


APPROVED = {"2027-w01-LI-newlist", "2027-w01-LI-daybefore"}  # HQ approved both as written, Dec 13


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in APPROVED:
        by[i]["status"] = "approved"
        by[i]["notes"] += "\nApproved by HQ as written (Dec 13); queue with the January set."


# Dec 10 brief, CUT: no carousel over 5 slides; Facebook gets single cards (Social trims before they load, Dec 13).
KEEP = {  # post id: 1-based slides kept, and the note
    "2026-w46-IG4-r2": ([1, 2, 3, 4, 6], "Trimmed to 5 slides (slide 5 dropped). HQ applied it in Buffer on Dec 13, 11:27 AM CT, with uploaded assets."),
    "2026-w51-FB-touches": ([1], "Trimmed to its first card (Facebook single cards). HQ applied it in Buffer on Dec 13, 11:27 AM CT."),
    "2026-w48-IG-thanks-r2": ([1], "Cut to its first card, the new holiday slide (Dec 13): slides 2 to 4 ran on Instagram on Nov 22 (HQ, Dec 13: no repeats within 60 days). \"Swipe for what to say.\" cut from the caption to match."),
    "2026-w52-FB-thanks-holiday": ([1], "Trimmed to its first card (Dec 13); the line \"The slides show what to say to each.\" was cut to match. HQ to confirm the cut."),
    "2026-w51-FB-firstjob": ([1], "Trimmed to its first card (Dec 13); the text already lists the four steps."),
}


MOVE = {  # post id: new date and the note (HQ, Dec 13: no repeats within 60 days)
    "2026-w47-IG-resume-r2": ("2027-01-22", "Moved from Thu Jan 7 to Fri Jan 22 (Dec 13): IG-resume ran on Nov 15, and the same carousel can't run again within 60 days. Still 6 slides: trim to 5 before it loads."),
}


def apply(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, (d, note) in MOVE.items():
        by[i]["date"] = d
        by[i]["notes"] += "\n" + note
    for i, (keep, note) in KEEP.items():
        e = by[i]
        e["files"] = [e["files"][k - 1] for k in keep]
        if len(e["files"]) == 1 and e["format"] == "carousel":
            e["format"] = "image"
        e["notes"] += "\n" + note


# Philip's own posts (HQ, Dec 13): he scheduled them himself in Buffer; never edit, move or delete them.
OWN = ("Philip's own post: he scheduled it himself in Buffer (Dec 13). HQ reworked it on Dec 13 under his ruling that HQ may rework, "
       "reschedule or delete his Buffer posts; it stays his until HQ says otherwise.")
PHIL = [  # week, pid, date, time, title, Buffer ID, extra notes
    ("2027-w01", "LI-27of39", "2027-01-04", "08:47", "27 of 39 into interviews", "6b1ee852cc218f1d97c1492e",
     ["Moved by HQ from Mon Dec 21 to Mon Jan 4 (Dec 13) and reworked: result in founder.ts:82's words (Philip, Dec 13: \"yes 27\"). On a Monday (an H day) as his own post."]),
    ("2027-w01", "LI-lastcall-phil", "2027-01-08", "08:37", "Free sprints end Monday", "6b1ee72f576400542894b6a4",
     ["Takes Fri Jan 8 from LI-lastcall, which is replaced."]),
]
for (w, p, d, t, ti, bid, n) in PHIL:
    NOTES_D13[f"{w}-{p}"] = [OWN] + n + [f"Buffer post {bid}."]
LATER |= {f"{w}-{p}" for (w, p, d, t, ti, bid, n) in PHIL}


def specs_own(entry):
    out = []
    for (w, p, d, t, ti, bid, n) in PHIL:
        e = entry(w, p, channel="linkedin", date=d, time=t, title=ti, format="text", status="approved", postedVia="buffer")
        e["utm_content"] = e["text"].split("utm_content=")[1].split()[0]
        out.append(e)
    return out


def record_own(SPECS):
    by = {e["id"]: e for e in SPECS}
    by["2027-w01-LI-lastcall"]["status"] = "replaced"
    by["2027-w01-LI-lastcall"]["notes"] += "\nReplaced (Dec 13): Philip scheduled his own last-call post for Fri Jan 8, 8:37 AM (LI-lastcall-phil)."
    by["2027-w01-LI-planpipe"]["notes"] += ("\nEdited by Philip in Buffer on Dec 13: the story is now one line pointing back to the Dec 8 ClickUp post. "
                                             "HQ kept his text and tagged ClickUp (Dec 13).")


# Founder stories, HQ's picks (Dec 13): LI-deel Tue Dec 22, LI-google Tue Dec 29; HQ checks facts before loading.
FOUNDER = [  # week, pid, date, time, title, slug, extra notes
    ("2026-w52", "LI-deel", "2026-12-22", "09:17", "The target account playbook", "li-1222-playbook",
     ["Takes Tue Dec 22 from LI-holidaynote (replaced). Deel named untagged: its LinkedIn ID is pending."]),
    ("2026-w53", "LI-google", "2026-12-29", "09:03", "The partner program", "li-1229-partner",
     ["Takes Tue Dec 29 from LI-ooo (replaced). Google named untagged: its LinkedIn ID is pending. SCHEDULE when the rolling window reaches it."]),
    ("2027-w04", "LI-oneplaybook", "2027-01-26", "09:01", "Three jobs, one playbook", "li-0126-playbook",
     ["Takes Tue Jan 26 from LI-math (retired, HQ Dec 13). Deel and Google named untagged: IDs pending. SCHEDULE when the rolling window reaches it."]),
]
FN = ["Founder story (Dec 10 brief, GROW): HQ's pick, Dec 13. Facts only from playbook §1's founder.ts lines; no result numbers. HQ checks every fact against founder.ts before loading."]
for (w, p, d, t, ti, slug, n) in FOUNDER:
    NOTES_D13[f"{w}-{p}"] = LI_N + FN + n + [f"utm_content slug (HQ, Dec 4): {slug}."]
LATER |= {f"{w}-{p}" for (w, p, d, t, ti, slug, n) in FOUNDER}


def specs_founder(entry):
    out = []
    for (w, p, d, t, ti, slug, n) in FOUNDER:
        e = entry(w, p, channel="linkedin", date=d, time=t, title=ti, format="text", status="approved")
        assert f"utm_content={slug}" in e["text"], p
        e["utm_content"] = slug
        out.append(e)
    return out


def record_founder(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, new in (("2026-w52-LI-holidaynote", "LI-deel"), ("2026-w53-LI-ooo", "LI-google"), ("2027-w03-LI-math", "LI-oneplaybook")):
        by[i]["status"] = "replaced"
        by[i]["notes"] += f"\nReplaced (Dec 13): the weekly Tuesday founder story ({new}, HQ's pick) takes this slot."
    t = by["2026-w48-IG-thanks-r2"]
    t["status"] = "approved"
    t["notes"] += "\nApproved by HQ as one image (Dec 13): p01_thanks_1_pink_holiday.png, its alt text, the caption without the swipe line. Goes in Wednesday's SCHEDULE."
    by["2027-w03-LI-math"]["notes"] += "\nRetired by HQ (Dec 13): the price line is already in most launch-month posts. It can come back on a later non-Tuesday slot after launch if it still fits."
    by["2026-w52-LI-deel"]["postedVia"] = "buffer"
    by["2026-w52-LI-deel"]["notes"] += "\nScheduled by HQ on Dec 13 from schedule/2026-12-13-deel.json: Buffer post 6b1f1d815764005428a509bd, Tue Dec 22, 9:17 AM CT. HQ checked the facts against founder.ts. Deel's tag: if its page ID is verified before Sun Dec 20, HQ adds it by editing the post; otherwise it runs untagged."
    v = by["2027-w01-FB-varplan"]
    v["postedVia"] = "buffer"
    v["notes"] += "\nScheduled by HQ on Dec 13 from schedule/2026-12-13.json: Buffer post 6b1f1c2ebee0e9daae0936d1, Wed Jan 6, 9:17 AM CT."


# Pricing rule (Philip, Dec 14, via HQ): free to try in every Day60 post, no pricing-change posts. HQ approved Social's audit
# (2027-01/pricing-rule-audit-dec14.md) on Dec 14; HQ made the 18 Buffer edits, Social the library ones.
PRICING_EDITED = [
    "2026-w46-IG4-r2",
    "2026-w47-IG-onejob-r2",
    "2026-w47-IG-redpen-r2",
    "2026-w47-IG-resume-r2",
    "2026-w48-IG-thanks-r2",
    "2026-w49-FB-PH",
    "2026-w49-FB-stronger",
    "2026-w49-IG-PH",
    "2026-w49-IG-stronger",
    "2026-w49-LI-PH",
    "2026-w51-FB-demo",
    "2026-w51-FB-firstjob",
    "2026-w51-FB-guide",
    "2026-w51-FB-hook",
    "2026-w51-FB-phonetest",
    "2026-w51-FB-touches",
    "2026-w51-FB-varemail",
    "2026-w51-FB-wishlist",
    "2026-w51-IG-dearteam",
    "2026-w51-IG-demo",
    "2026-w51-IG-guide",
    "2026-w51-IG-phonetest",
    "2026-w51-IG-varemail",
    "2026-w51-IG-wishlist",
    "2026-w51-LI-thennow",
    "2026-w52-FB-christmas",
    "2026-w52-FB-postingwords",
    "2026-w52-FB-recipe",
    "2026-w52-FB-returns",
    "2026-w52-FB-table",
    "2026-w52-FB-thanks-holiday",
    "2026-w52-FB-threejobs",
    "2026-w52-IG-christmas",
    "2026-w52-IG-postingwords",
    "2026-w52-IG-recipe",
    "2026-w52-IG-returns",
    "2026-w52-IG-table",
    "2026-w52-IG-threejobs",
    "2026-w52-LI-deel",
    "2026-w52-LI-party",
    "2026-w53-FB-five",
    "2026-w53-FB-lastcall",
    "2026-w53-FB-newyear",
    "2026-w53-FB-ooo",
    "2026-w53-FB-question",
    "2026-w53-FB-readline",
    "2026-w53-FB-yearlist",
    "2026-w53-IG-five",
    "2026-w53-IG-lastcall",
    "2026-w53-IG-newyear",
    "2026-w53-IG-ooo",
    "2026-w53-IG-question",
    "2026-w53-IG-readline",
    "2026-w53-IG-yearlist",
    "2026-w53-LI-google",
    "2027-w01-FB-instead",
    "2027-w01-FB-varplan",
    "2027-w01-IG-instead",
    "2027-w01-IG-varplan",
    "2027-w01-LI-27of39",
    "2027-w01-LI-lastcall-phil",
    "2027-w01-LI-varemail",
    "2027-w01-LIP-askonce",
    "2027-w01-LIP-finalround",
    "2027-w01-LIP-firsthour",
    "2027-w01-LIP-ghosted",
    "2027-w01-LIP-noreply",
    "2027-w01-LIP-noshow",
    "2027-w01-LIP-notyet",
    "2027-w01-LIP-switch",
    "2027-w02-LI-45min",
    "2027-w03-LI-onejob",
    "2027-w04-LI-oneplaybook"
]
PRICING_RETIRED = {
    "2027-w01-FB-startfree": "\"Free sprints end January 11\" post",
    "2027-w01-IG-startfree": "\"Free sprints end January 11\" post",
    "2027-w01-FB-buys": "\"What under $3 a day buys\"",
    "2027-w01-IG-buys": "\"What under $3 a day buys\"",
    "2027-w01-LIP-launch": "\"Starting today, a Day60 sprint is $179\" (page draft)",
    "2027-w01-LI-charging": "\"As of January 11, a Day60 sprint is $179\"",
    "2027-w01-FB-reel": "\"What under $3 a day buys, in 18 seconds\" (Reel)",
    "2027-w01-IG-reel": "\"What under $3 a day buys, in 18 seconds\" (Reel)",
    "2027-w01-FB-45min": "\"Under 45 minutes a day. Under $3 a day.\" with $179 on the slides",
    "2027-w01-IG-45min": "\"Under 45 minutes a day. Under $3 a day.\" with $179 on the slides",
    "2027-w01-LI-buys": "\"What under $3 a day buys\""
}


def record_pricing(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in PRICING_EDITED:
        by[i]["notes"] += "\nDec 14 pricing rule (Philip): edited to say free to try, no pricing-change lines (HQ approved Social's audit)."
    for i, why in PRICING_RETIRED.items():
        by[i]["status"] = "replaced"
        by[i]["notes"] += f"\nRetired Dec 14 (Philip's pricing rule, HQ approved): built around the paid switch ({why})."
    by["2027-w01-LI-lastcall-phil"]["notes"] += "\nBuffer's copy lost its Day60 tag when HQ moved the word on Dec 14 (HQ: fine as plain text)."


# Dec 14 slot fills (HQ approved): approved February posts move up into the retired January slots, with "free to try".
SLOT_FILLS = {"2026-w51-IG-bullet": "2027-01-07", "2026-w51-IG-wordfile": "2027-01-10", "2026-w46-IG5-r2": "2027-01-13",
              "2026-w47-IG-firstjob-r2": "2027-01-20", "2026-w51-FB-wordfile": "2027-01-10", "2026-w51-FB-dearteam": "2027-01-11",
              "2026-w51-FB-bullet": "2027-01-13", "2026-w51-LI-firstline": "2027-01-15"}
FILL_KEEP = {"2026-w46-IG5-r2": [1, 2, 3, 4, 5], "2026-w47-IG-firstjob-r2": [1, 2, 3, 4, 5]}  # slide 6 dropped: the caption carries it
JAN12 = ("2027-w02", "LI-jan12", "2027-01-12", "09:21", "Try it free on one job")
NOTES_D13[f"{JAN12[0]}-{JAN12[1]}"] = LI_N + [
    "Ads & Launch's post (day60 repo 17bd417), passed on by HQ Dec 14. DRAFT, pending Philip's review on Dec 16: HQ says when he approves or sends edits.",
    "No link in the body and no hashtags; Ads & Launch's first comment (Philip by hand) is in posts.md. Buffer can't post a LinkedIn first comment.",
    "Replaces LI-charging (retired Dec 14). Lookups-off wording in paragraph 3; HQ picks the lookups-on line on Fri Jan 8 if lookups are on."]
LATER |= {f"{JAN12[0]}-{JAN12[1]}"}


def specs_jan12(entry):
    w, p, d, t, ti = JAN12
    return [entry(w, p, channel="linkedin", date=d, time=t, title=ti, format="text", status="draft")]


def record_fills(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, d in SLOT_FILLS.items():
        e = by[i]
        old = e["date"]
        e["date"] = d
        e["notes"] += f"\nMoved {old} -> {d} (Dec 14, HQ approved): fills a slot freed by Philip's pricing rule; now says free to try."
        if i in FILL_KEEP:
            e["files"] = [e["files"][k - 1] for k in FILL_KEEP[i]]
            e["notes"] += "\nTrimmed to 5 slides (slide 6 dropped; the caption carries it)."
