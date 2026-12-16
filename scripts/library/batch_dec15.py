"""Public figures' published work (HQ, Tue Dec 15, from Philip's ruling; playbook §4): four drafts for HQ, each built
on one career or work episode. Text from the Dec 15 section of 2026-12/wk51/posts.md byte for byte. Not in Buffer."""
import notes
from batch_dec6 import IG_N, FB_N, LI_N

DRAFT = "Drafted by Social (Tue Dec 15, public figures), for HQ's approval. Not in Buffer."
SLUG = "utm_content slug (HQ, Dec 4): {}."
PF = ("Public figures (playbook §4): named in plain text, never @-tagged; no picture, clip, logo or cover art of anyone; "
      "nothing says or implies they know, use or recommend Day60. Quotes checked word for word on the page below, fetched once.")
CARD = "2026-12/wk51/p06_sixty_days_pink.png"
W = "2026-w51"

NEW = [  # pid, channel, date, time, title, format, file, slug, source notes
    ("LI-podcooley", "linkedin", "2027-02-05", "09:12", "Know what you want first", "text", None, "li-0205-cooley",
     ["Source: The Mel Robbins Podcast, episode 443, with Professor Marina Cooley. https://www.melrobbins.com/episode/episode-443/ "
      "read Tue Dec 15, 2026. Page published 2026-10-10 (publish-date tag; no date shown on the page).",
      "Quote: transcript 54:00, Cooley, exact. Day60 idea: start with one job; a note that names one role asks for something.",
      "Takes Fri Feb 5, the one open Day60-lane day on Phil's profile before April."]),
    ("LI-podgrant", "linkedin", "2027-04-06", "10:38", "Old ties, new leads", "text", None, "li-0406-grant",
     ["Source: The Mel Robbins Podcast, episode 448, with Professor Adam Grant. https://www.melrobbins.com/episode/episode-448/ "
      "read Tue Dec 15, 2026. Page published 2026-10-22 (publish-date tag; no date shown on the page).",
      "Quotes: transcript, Grant, exact excerpts (38:30 to 39:08, and before 37:25). The reason and hesitation lines paraphrase 39:09.",
      "Day60 idea: old contacts first, then the four people closest to the hire. His 90% is not stretched to cold notes.",
      "The Day60 lane is full Feb 9 to Apr 2, so this takes the next open day; it isn't dated, so HQ can pull it forward."]),
    ("FB-podoneyes", "facebook", "2027-01-15", "18:13", "All you need is one yes", "text", None, "fb-0115-oneyes",
     ["Source: On Purpose with Jay Shetty, \"All You Need is 1 YES (How To Push Through Rejection)\", released 3.14.2025 "
      "as shown on the page. https://www.jayshetty.me/podcast/all-you-need-is-1-yes-how-to-push-through-rejection read Tue Dec 15, 2026.",
      "Quote: the episode title, exact. The second sentence paraphrases the page's description; the friend is not named.",
      "Day60 idea: one offer is the goal, so make each try count. Text only, no image."]),
    ("IG-podclear", "instagram", "2027-01-11", "12:08", "60 days, not 60 perfect days", "image", CARD, None,
     ["Source: Huberman Lab, \"Best Ways to Build Better Habits & Break Bad Ones | James Clear\", released 2026-01-05 as shown "
      "on the page. https://www.hubermanlab.com/episode/best-ways-to-build-better-habits-and-break-bad-ones-james-clear read Tue Dec 15, 2026.",
      "Quote: transcript, James Clear, exact. The \"His point\" line paraphrases the next sentences.",
      "Day60 idea: the slow days count most; aim small (one job, one note). Card is Day60's own words: pink, grid-safe "
      "between cobalt (Jan 9, 10) and mint (Jan 13)."]),
]
NOTES_D15 = {f"{W}-{p}": (LI_N if c == "linkedin" else FB_N[:1] + FB_N[2:] if f == "text" else IG_N) + [PF] + n + [DRAFT]
             + ([SLUG.format(s)] if s else []) for (p, c, d, t, ti, f, fl, s, n) in NEW}
LATER = set(NOTES_D15)


def specs(entry, one):
    notes.NOTES.update(NOTES_D15)
    out = []
    for (p, c, d, t, ti, f, fl, s, n) in NEW:
        kw = dict(channel=c, date=d, time=t, title=ti, format=f, status="draft")
        if fl:
            kw["files"] = one(W, p, fl)
        e = entry(W, p, **kw)
        if s:
            assert f"utm_content={s}" in e["text"], (p, s)
            e["utm_content"] = s
        assert "free to try" in e["text"].lower() and "@" not in e["text"], p
        out.append(e)
    return out


APPROVED = {f"{W}-{p}" for (p, *_rest) in NEW}  # HQ, Dec 15: all four as drafted, on these dates and times

# HQ, Dec 15: Instagram grid fix (any four in a row differ), same words on a new ground, before they load.
# Facebook keeps the cobalt copies (FB-instead, FB-wordfile): the grid rule is Instagram's.
REGROUND = {
    "2027-w01-IG-instead": ("2027-01/wk01/p06_insteadof_cobalt.png", "2027-01/wk01/p06_insteadof_ink.png",
                            "Jan 3 mint, Jan 5 cobalt (IG-varplan, in Buffer)"),
    "2026-w51-IG-wordfile": ("2026-12/wk51/p02_word_file_cobalt.png", "2026-12/wk51/p02_word_file_ink.png",
                             "Jan 9 cobalt (IG-stronger, in Buffer), Jan 11 pink"),
}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in APPROVED:
        by[i]["status"] = "approved"
        by[i]["notes"] += "\nApproved by HQ as drafted, on this date and time (Dec 15). HQ loads it into Buffer."
    for i, (old, new, why) in REGROUND.items():
        e = by[i]
        assert [f["path"] for f in e["files"]] == [old], (i, e["files"])
        e["files"] = [{"path": new, "alt": e["files"][0]["alt"]}]
        e["notes"] += (f"\nCard moved from cobalt to ink (Dec 15, HQ approved): same words; {why}. "
                       "Any four Instagram posts in a row differ. Facebook keeps the cobalt copy.")


# HQ's Buffer top-up, Wed Dec 16 (about 05:05Z), text and alt as in the library at b518634. Social read Buffer back
# (list_posts, Dec 16): all 11 scheduled at these times, texts and alt text match.
BUFFER_D16 = {
    "2026-w51-FB-wishlist": "6b221c0615fab30c3c58a9c7", "2026-w52-LI-party": "6b221c0815fab30c3c58ac3d",
    "2026-w51-IG-dearteam": "6b221c097015302f331ca201", "2026-w51-IG-phonetest": "6b221c0b3bd148c2c9acdc3d",
    "2026-w52-LI-length": "6b221c0dff6a6920646e3a57", "2026-w51-FB-phonetest": "6b221c0e7015302f331ca3a5",
    "2026-w51-IG-wishlist": "6b221c1015fab30c3c58b5b1", "2026-w48-IG-thanks-r2": "6b221c113926306790424adc",
    "2026-w52-FB-postingwords": "6b221c1215fab30c3c58b5ef", "2026-w52-FB-thanks-holiday": "6b221c143926306790424ee3",
    "2026-w52-IG-postingwords": "6b221c1615fab30c3c58b5f9",
}
TAGGED = {"2026-w52-LI-party": "Day60 page tagged", "2026-w52-LI-length": "Smartlead tagged"}


def record_buffer(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, bid in BUFFER_D16.items():
        e = by[i]
        e["postedVia"] = "buffer"
        e["notes"] += f"\nIn Buffer: scheduled by HQ in the Dec 16 top-up, post {bid}" + (f" ({TAGGED[i]})." if i in TAGGED else ".")
    e = by["2026-w49-IG-stronger"]
    assert [f["path"] for f in e["files"]] == ["2026-11/wk49/p06_make_stronger_cobalt.png"], e["files"]
    e["files"] = [{"path": "2026-11/wk49/p06_make_stronger_lime.png", "alt": e["files"][0]["alt"]}]
    e["notes"] += ("\nCard moved from cobalt to lime (Dec 15, HQ approved; HQ swapped it in Buffer Dec 16, same words and alt text): "
                   "Jan 5 (IG-varplan) is cobalt too. Any four Instagram posts in a row differ. FB-stronger keeps the cobalt card.")


# Philip approved these in the Post Library (Tue Dec 15, 22:57:10Z to 22:57:37Z); HQ confirmed against the log and said
# to mark them approved (Dec 16). Texts unchanged since. LIP-ghosted stays a draft: Philip approved it before the Dec 14
# pricing edit, so he still needs to see the edited text (HQ's follow-up).
PHIL_OK = ["2027-w01-LIP-noreply", "2027-w01-LIP-firsthour", "2027-w01-LIP-switch", "2027-w01-LIP-askonce",
           "2027-w01-LIP-finalround", "2027-w01-LIP-notyet", "2027-w01-LIP-noshow", "2027-w02-LI-jan12"]


def record_phil_ok(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in PHIL_OK:
        e = by[i]
        assert e["status"] == "draft", (i, e["status"])
        e["status"] = "approved"
        if e["channel"] == "linkedin-page":
            e["notes"] += ("\nApproved by Philip in the Post Library (Dec 15, 22:57Z); HQ confirmed (Dec 16). Stays out of Buffer: "
                           "the Day60 page channel is locked.")
        else:
            e["notes"] += ("\nApproved by Philip in the Post Library (Dec 15, 22:57Z); HQ confirmed (Dec 16). HQ schedules it in a "
                           "regular top-up nearer the date.")
