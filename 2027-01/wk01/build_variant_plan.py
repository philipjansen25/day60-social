"""Variant of last week's best Day60 post (HQ, Dec 4: "two new variants of last week's best Day60 post").

Best Day60 post Dec 2 to Dec 8 by Buffer's numbers: LinkedIn Tue Dec 8, Phil's story (LI-story: "ClickUp had an
opening for a Sales Development Manager."; 5,309 reach, 8,135 impressions, 17 reactions, 2 comments; Buffer, read
Dec 9). Same idea, new picture: a 13-page plan got the job, and three lines about their team will do. One card,
cobalt ground. One lime element (the "Three lines" sticker, a fill with ink text). No "Link in bio" on the card,
so Facebook uses it as it is.

2027-01/wk01/t04_variant_plan_cobalt.png 1080x1350   IG-varplan Tue Jan 5, FB-varplan Wed Jan 6 (drafts for HQ)

Run from repo root: python3 2027-01/wk01/build_variant_plan.py
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))
sys.path.insert(0, os.path.join(ROOT, "design-system"))
from grounds import *  # noqa

TMP = tempfile.mkdtemp(prefix="varplan_")
ROWS = [
    ("Their team", "one thing they're working on"),
    ("Your proof", "one line that shows you can help"),
    ("Your question", "one they can answer in a line"),
]


def row(i, who, what):
    line = f"border-top:3px solid {MUTED};padding-top:20px;margin-top:20px;" if i else ""
    return (f'<div style="{line}"><div style="font-size:36px;line-height:1.15;font-weight:700">{who}</div>'
            f'<div style="font-size:31px;line-height:1.2;color:{MUTED_TEXT};margin-top:6px">{what}</div></div>')


g = "cobalt"
rows = "".join(row(i, a, b) for i, (a, b) in enumerate(ROWS))
card = (f'<div class="card" style="position:absolute;left:72px;top:500px;width:920px;padding:34px 40px 38px">'
        f'<div style="margin-bottom:24px"><span class="sticker" style="background:{LIME};font-size:26px">Three lines</span></div>'
        f'{rows}</div>')
body = (f'<div class="c d" style="position:absolute;left:72px;top:170px;width:920px;font-size:92px;line-height:1.02;color:{WHITE}">A 13-page plan<br>got the job.</div>'
        f'<div class="c" style="position:absolute;left:72px;top:400px;width:920px;font-size:40px;font-weight:700;color:{WHITE}">You need three lines.</div>'
        + card
        + spark(960, 150, 48, PINK) + spark(1012, 236, 28, WHITE)
        + foot_g(g))
html = cover_page(body, g)

if __name__ == "__main__":
    p = os.path.join(TMP, "t04_variant_plan_cobalt.html"); open(p, "w").write(html)
    jobs = [{"html": p, "png": os.path.join(WK, "t04_variant_plan_cobalt.png"), "w": 1080, "h": 1350}]
    jf = os.path.join(TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
