"""Demo video v2 (Philip's yes via HQ, Tue Dec 8): one LinkedIn post and one Instagram Reel. The files live on branch
media/demo-v2 at a pinned commit (QA, Dec 8), not on main; each file entry carries that commit, and
scripts/check-library.mjs reads the bytes with git. Text from the Dec 8 section of 2026-12/wk50/posts.md."""
import notes

COMMIT = "813b763370316f7cd0b49afa1cf8ed9a5174d391"
VIDEO = "2026-12/video/day60-demo-v2-1080x1920.mp4"
COVER = "2026-12/video/day60-demo-v2-cover-1080x1920.png"
RAW = f"https://raw.githubusercontent.com/philipjansen25/day60-social/{COMMIT}/"
SRC = ("Demo video v2 (Philip's yes via HQ, Dec 8; QA recorded it on the demo account, invented job seeker, swapped names "
       "and facts, opens with \"Illustrative: names changed.\"). Files on branch media/demo-v2 at 813b763, checked by Social "
       "against HQ's sizes and sha256 (Dec 8): mp4 17,604,023 bytes, 67.6 s, 1080x1920; cover 139,496 bytes.")
OK = "Slot, caption and move approved by HQ (Dec 8). No price, no real names, never suggests Day60 applies for you."
NOTES_D8 = {
    "2026-w50-IG-demoreel": ["Publishes through Buffer, automatically, as an Instagram Reel with the QA cover if Buffer allows it.",
                             "No link in the caption; the bio link stays as it is.", SRC, OK,
                             "Replaces IG5-r2 on Thu Dec 10 (IG5-r2 to Buffer drafts and to Sat Feb 6). This week's one Reel."],
    "2026-w50-LI-demo": ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a video post.",
                         "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).", "Inside 8 AM to 12:59 PM CT (Philip, Nov 24).",
                         SRC, OK, "HQ's first line (Dec 8): a sprint is 60 days, the video shows one job.",
                         "Replaces LI-extension on Fri Dec 11 (LI-extension to Buffer drafts and to Fri Apr 2).",
                         "utm_content slug (HQ, Dec 4): li-1211-demo."],
}
LATER = set(NOTES_D8)
MOVE = {
    "2026-w53-LI-extension": ("2027-04-02", "09:44", "MOVED Dec 8: the demo video takes Fri Dec 11 (HQ). HQ moves it to Buffer drafts (post 6b1691e67efd394917f44870 kept); the next open LinkedIn Day60 day is Fri Apr 2."),
    "2026-w46-IG5-r2": ("2027-02-06", "07:04", "MOVED Dec 8: the demo Reel takes Thu Dec 10 (HQ). HQ moves it to Buffer drafts (post 6b1191340b6844dfee231460 kept); Instagram's next open day is Sat Feb 6."),
}


def specs(entry, one):
    notes.NOTES.update(NOTES_D8)
    v = {"path": VIDEO, "alt": "", "commit": COMMIT}
    c = {"path": COVER, "alt": "A 60-day job-search sprint for anyone looking for work.", "commit": COMMIT}
    ig = entry("2026-w50", "IG-demoreel", channel="instagram", date="2026-12-10", time="19:37", status="approved",
               title="One job, start to finish", format="video", files=[v, c])
    li = entry("2026-w50", "LI-demo", channel="linkedin", date="2026-12-11", time="09:44", status="approved",
               title="One job in Day60", format="video", files=[dict(v)])
    li["utm_content"] = "li-1211-demo"
    return [ig, li]


def apply(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, (d, t, why) in MOVE.items():
        by[i].update(date=d, time=t, postedVia="")
        by[i]["notes"] += f"\n{why}"


# Scheduled by HQ from the Dec 8 SCHEDULE; IDs from HQ, Dec 8. The Reel's cover is the frame at 1 s (Buffer takes a
# frame offset, not a png). HQ's ruling on the flag: post as is; the on-screen 178,021 is the product's live /jobs
# screen on the day it was recorded; the "more than 147,000" rule covers our own words.
BUFFER = {"2026-w50-IG-demoreel": "6b17e15207c0aaa851d6b5c2", "2026-w50-LI-demo": "6b17e4802ad9763be7369e21"}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, bid in BUFFER.items():
        by[i]["postedVia"] = "buffer"
        by[i]["notes"] += f"\nIn Buffer: scheduled by HQ from the Dec 8 SCHEDULE, post {bid}."
    by["2026-w50-IG-demoreel"]["notes"] += "\nCover: Buffer takes only a frame offset, so the cover is the frame at 1 s (HQ, Dec 8)."
    for i in ("2026-w50-IG-demoreel", "2026-w50-LI-demo"):
        by[i]["notes"] += "\nOn-screen job count (178,021 at 7,759 companies) is the product's live screen when recorded; HQ: post as is (Dec 8)."
    for i in ("2026-w53-LI-extension", "2026-w46-IG5-r2"):
        by[i]["notes"] += "\nNow a draft in Buffer (HQ, Dec 8)."
