"""Then vs now card (HQ, Tue Dec 1, from a viral example Philip sent; format reference in playbook §3).

2027-01/wk01/p05_thennow_cobalt.png 1080x1350   FB-thennow Sat Dec 5, IG-thennow Sun Dec 6 (moved up by HQ, Dec 1)
(p05_thennow_pink.png was the first render, for Jan 7 and 9; on Dec 6 pink would sit two days after IG-review's pink.)

Three short lists, four lines each, 2 to 5 words a line, the turn in the last block. Our own lines: no years,
no numbers but the 4 people, nothing from the example's text. A plain text card, never a fake tweet or screenshot.
Grid: Dec 3 coral, Dec 4 pink, Dec 5 mint, Dec 6 cobalt (the slot IG-stronger's cobalt card held), Dec 7 ink: any 4 in a row differ.
One lime element (the last block's label, a fill with ink text); lime is never text.
No "Link in bio" on the card, so Facebook uses it as it is.

Run from repo root: python3 2027-01/wk01/build_thennow.py
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))
sys.path.insert(0, os.path.join(ROOT, "design-system"))
from grounds import *  # noqa

TMP = tempfile.mkdtemp(prefix="thennow_")
BLOCKS = [
    ("Job hunting, before", ["Hear about an opening", "Know someone there", "Have a real conversation", "Get an answer"], WHITE),
    ("Job hunting, now", ["Apply through a portal", "Fill in the same fields", "Wait for an email", "Hear nothing back"], WHITE),
    ("What still works", ["Apply", "Find the 4 people", "Write each a short note", "Follow up once"], LIME),
]


def block(top, label, lines, label_bg, card=False):
    rows = "".join(f'<div style="margin-top:{0 if i == 0 else 6}px">{t}</div>' for i, t in enumerate(lines))
    color = f"color:{INK};" if card else ""  # the card is white, so its text stays ink on any ground
    box = (f'background:{WHITE};border:5px solid {INK};border-radius:28px;box-shadow:10px 10px 0 {INK};padding:26px 34px;'
           if card else "padding:0 4px;")
    return (f'<div class="{"" if card else "c"}" style="position:absolute;left:72px;top:{top}px;width:{760 if card else 900}px;{box}{color}">'
            f'<span class="sticker" style="background:{label_bg};font-size:26px">{label}</span>'
            f'<div style="margin-top:20px;font-size:44px;font-weight:700;line-height:1.22">{rows}</div></div>')


g = "cobalt"
body = (block(110, *BLOCKS[0][:2], BLOCKS[0][2])
        + block(470, *BLOCKS[1][:2], BLOCKS[1][2])
        + block(830, *BLOCKS[2][:2], BLOCKS[2][2], card=True)
        + f'<div style="position:absolute;right:64px;top:930px">{tick("pointing", 200)}</div>'
        + spark(930, 120, 56, WHITE) + spark(1000, 520, 34, PINK)
        + foot_g(g))
html = cover_page(body, g)

if __name__ == "__main__":
    p = os.path.join(TMP, "p05_thennow_cobalt.html"); open(p, "w").write(html)
    jobs = [{"html": p, "png": os.path.join(WK, "p05_thennow_cobalt.png"), "w": 1080, "h": 1350}]
    jf = os.path.join(TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
