"""Variant of last week's best Day60 post (HQ, Dec 4: "two new variants of last week's best Day60 post").

Best Day60 post Nov 29 to Dec 5 by Buffer's numbers: LinkedIn Tue Dec 1, "They're right about the email." (706 reach,
1,037 impressions, 2 comments). Same idea, new picture: the advice going around is right, and the missing part is
who gets the note. One card, ink ground. One lime element (the "Four notes" sticker, a fill with ink text).
No "Link in bio" on the card, so Facebook uses it as it is.

2026-12/wk51/t03_variant_email_ink.png 1080x1350   IG-varemail Sun Dec 13, FB-varemail Sun Dec 13 (drafts for HQ)

Run from repo root: python3 2026-12/wk51/build_variant_email.py
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))
sys.path.insert(0, os.path.join(ROOT, "design-system"))
from grounds import *  # noqa

TMP = tempfile.mkdtemp(prefix="varemail_")
ROWS = [
    ("The hiring manager", "one problem their team has"),
    ("Their boss", "why their goal is yours too"),
    ("Someone on the team", "one real question"),
    ("The recruiter", "the role, and when you're free"),
]


def row(i, who, what):
    line = f"border-top:3px solid {MUTED};padding-top:20px;margin-top:20px;" if i else ""
    return (f'<div style="{line}"><div style="font-size:36px;line-height:1.15;font-weight:700">{who}</div>'
            f'<div style="font-size:31px;line-height:1.2;color:{MUTED_TEXT};margin-top:6px">{what}</div></div>')


g = "ink"
rows = "".join(row(i, a, b) for i, (a, b) in enumerate(ROWS))
card = (f'<div class="card" style="position:absolute;left:72px;top:470px;width:920px;padding:34px 40px 38px">'
        f'<div style="margin-bottom:24px"><span class="sticker" style="background:{LIME};font-size:26px">Four notes</span></div>'
        f'{rows}</div>')
body = (f'<div class="c d" style="position:absolute;left:72px;top:170px;width:920px;font-size:92px;line-height:1.02;color:{WHITE}">They’re right about the email.</div>'
        f'<div class="c" style="position:absolute;left:72px;top:390px;width:920px;font-size:40px;font-weight:700;color:{WHITE}">Now send four.</div>'
        + card
        + spark(960, 150, 48, PINK) + spark(1012, 236, 28, WHITE)
        + foot_g(g))
html = cover_page(body, g)

if __name__ == "__main__":
    p = os.path.join(TMP, "t03_variant_email_ink.html"); open(p, "w").write(html)
    jobs = [{"html": p, "png": os.path.join(WK, "t03_variant_email_ink.png"), "w": 1080, "h": 1350}]
    jf = os.path.join(TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
