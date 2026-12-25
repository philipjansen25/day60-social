"""HQ's weekend batch (asked Fri Dec 11): nine drafts for the Day60 LinkedIn page, channel `linkedin-page` (HQ, Dec 11:
added to the library and checker, drafts only while Buffer has the page channel locked on the free plan). Six come from
the most common problems in the Reddit alerts (233 threads, Nov 20 to Dec 11; no usernames, no quotes), three are
launch-week posts. Text from the Dec 11 section of 2027-01/wk01/posts.md byte for byte."""
import notes

PAGE_N = ["Day60 LinkedIn page (not Phil's profile), as a text post. Locked in Buffer on the free plan, so it stays a draft (HQ, Dec 11).",
          "Inside 8 AM to 12:59 PM CT, never on a multiple of 5, never in Phil's minute that day.",
          "No company tags: the post names no company."]
DRAFT = "Drafted by Social (HQ's weekend batch, Dec 11), for HQ's approval."
REDDIT = "Built from a common problem in the Reddit alerts ({}); no usernames, no quotes."
DATED = "Names the launch date, Mon Jan 11; the two dated lines are HQ's, word for word; utm_campaign=3aday."
NEW = [  # pid, date, time, title, extra notes
    ("LIP-ghosted", "2027-01-06", "09:41", "A good interview, then silence", [REDDIT.format("about 1 in 10 threads"), DATED]),
    ("LIP-noreply", "2027-01-07", "10:23", "Hundreds of applications, no interviews", [REDDIT.format("about 1 in 12 threads"), DATED]),
    ("LIP-launch", "2027-01-11", "09:13", "What changes, what doesn't", ["Launch day. Price words are HQ's approved lines only."]),
    ("LIP-firsthour", "2027-01-13", "08:47", "Your first hour in a sprint", ["Launch week."]),
    ("LIP-notyet", "2027-01-14", "11:06", "Four reasons a send waits", ["Launch week. The four reasons are options on Today's \"Not sending yet?\" list (demo video); the fixes are ours."]),
    ("LIP-switch", "2027-01-20", "10:52", "Changing careers with no network", [REDDIT.format("about 1 in 7 threads, the largest group")]),
    ("LIP-askonce", "2027-01-21", "09:28", "An offer: how hard to push", [REDDIT.format("about 1 in 15 threads")]),
    ("LIP-finalround", "2027-01-27", "11:43", "Shortlisted, then second choice", [REDDIT.format("about 1 in 18 threads")]),
    ("LIP-noshow", "2027-01-28", "10:37", "The interviewer didn't show", [REDDIT.format("about 1 in 20 threads")]),
]
SLUG = {"LIP-ghosted": "lip-0106-ghosted", "LIP-noreply": "lip-0107-pile", "LIP-launch": "li-0111-launch", "LIP-firsthour": "lip-0113-firsthour",
        "LIP-notyet": "lip-0114-notyet", "LIP-switch": "lip-0120-switch", "LIP-askonce": "lip-0121-askonce", "LIP-finalround": "lip-0127-finalround",
        "LIP-noshow": "lip-0128-noshow"}
NOTES_D11 = {f"2027-w01-{p}": PAGE_N + n + [DRAFT, f"utm_content slug (HQ, Dec 4): {SLUG[p]}."] for (p, d, t, ti, n) in NEW}
LATER = set(NOTES_D11)


def specs(entry, one):
    notes.NOTES.update(NOTES_D11)
    out = []
    for (p, d, t, ti, n) in NEW:
        e = entry("2027-w01", p, channel="linkedin-page", date=d, time=t, title=ti, format="text", status="draft")
        assert f"utm_content={SLUG[p]}" in e["text"], p
        e["utm_content"] = SLUG[p]
        out.append(e)
    return out
