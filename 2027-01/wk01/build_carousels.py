"""Two approved Instagram tiles rebuilt as 5-slide carousels (HQ, Dec 24, format test). Same ideas and captions.

p08_one_job_2..5.png    IG-five     Sat Jan 2: slide 1 is the approved lime tile (2026-12/wk53/p06_one_job_lime.png),
                        then one slide for each of the caption's four steps.
p09_six_lines_1..5.png  IG-instead  Mon Jan 4: cobalt cover, two swaps a slide, then the approved table to save.

Run from repo root: python3 2027-01/wk01/build_carousels.py
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WK)
import build_insteadof as io6
from grounds import *  # noqa
ROOT = io6.ROOT
TMP = tempfile.mkdtemp(prefix="car5_")
jobs = []


def out(name, html):
    p = os.path.join(TMP, name + ".html"); open(p, "w").write(html)
    jobs.append({"html": p, "png": os.path.join(WK, name + ".png"), "w": 1080, "h": 1350})


def count(n, color=MUTED_TEXT):
    return f'<div style="position:absolute;right:72px;top:84px;font-size:32px;font-weight:700;color:{color}">{n} / 5</div>'


def box(top, html, w=936, bg=WHITE):
    return (f'<div class="card" style="position:absolute;left:72px;top:{top}px;width:{w}px;padding:36px 42px;background:{bg};'
            f'font-size:44px;font-weight:700;line-height:1.3">{html}</div>')


def step(n, slide, head, size, body):
    out(f"p08_one_job_{slide}", page(
        count(slide)
        + f'<div class="step d" style="position:absolute;left:72px;top:150px">{n}</div>'
        + f'<div class="d" style="position:absolute;left:72px;right:72px;top:310px;font-size:{size}px">{head}</div>'
        + body + foot()))


def tk(pose, top, w=290):
    return f'<div style="position:absolute;right:72px;top:{top}px">{tick(pose, w)}</div>'


def F(t):
    return f'<span class="fill">{t}</span>'


blank = "".join(f'<div style="display:flex;gap:22px;align-items:flex-end;margin-top:{0 if i == 1 else 20}px"><span>{i}.</span>'
                f'<span style="flex:1;border-bottom:4px solid {INK};margin-bottom:10px"></span></div>' for i in range(1, 6))
step(1, 2, f"Write down {F('five jobs')} you&rsquo;d actually take.", 104,
     box(680, blank, 580) + tk("running", 720))
picked = "".join(f'<div style="display:flex;gap:22px;align-items:center;margin-top:{0 if i == 1 else 20}px;'
                 f'color:{INK if i == 2 else MUTED_TEXT}"><span>{i}.</span>'
                 + (F("This one") if i == 2 else f'<span style="flex:1;border-bottom:4px solid {MUTED_TEXT}"></span>')
                 + '</div>' for i in range(1, 6))
step(2, 3, "Pick the one you want most.", 116, box(680, picked, 600) + tk("pointing", 720))
step(3, 4, "Find the person that role reports to.", 116,
     box(700, f'<div class="lbl" style="font-size:28px;color:{MUTED_TEXT};margin-bottom:14px">Example posting</div>'
              f'Account Executive<br>Reports to:<br>{F("Head of Sales")}', 600)
     + tk("celebrating", 700))
step(4, 5, "Send them a short note.", 116,
     box(610, f"1. One problem their team has<br>2. One line of proof<br>3. {F('One easy question')}", 936)
     + f'<div style="position:absolute;left:76px;top:925px;width:580px;font-size:42px;font-weight:700;line-height:1.28">'
       f'Five good jobs beat fifty applications you don&rsquo;t remember sending.</div>' + tk("waving", 900, 260))

# ---- IG-instead
R = io6.ROWS
strike = f"text-decoration:line-through;text-decoration-color:{CORAL_TEXT};text-decoration-thickness:6px;color:{MUTED_TEXT}"
out("p09_six_lines_1", cover_page(
    f'<div style="position:absolute;left:72px;top:72px"><span class="sticker" style="background:{PINK};font-size:30px">Message craft</span></div>'
    f'<div class="d" style="position:absolute;left:72px;right:72px;top:200px;font-size:140px;color:{WHITE}">Six lines to swap before your next note.</div>'
    + box(850, f'<span style="{strike}">{R[0][0]}</span>', 600)
    + tk("pointing", 800) + spark(930, 90, 60, PINK) + spark(1000, 190, 34, MINT) + foot_g("cobalt"), "cobalt"))


def swap(top, left, right):
    col = "flex:1;padding:36px 34px;min-height:330px"
    return (f'<div class="card" style="position:absolute;left:72px;right:72px;top:{top}px;padding:0;overflow:hidden;display:flex">'
            f'<div style="{col};border-right:4px solid {INK}"><span class="sticker" style="background:{PINK};font-size:26px">Instead of</span>'
            f'<div style="margin-top:44px;font-size:48px;line-height:1.24;{strike}">{left}</div></div>'
            f'<div style="{col}"><span class="sticker" style="background:{LIME};font-size:26px">Write</span>'
            f'<div style="margin-top:44px;font-size:52px;line-height:1.2;font-weight:700">{right}</div></div></div>')


for k, head in enumerate(["Be specific.", "Give a reason, then proof.", "Use a name. Skip the sorry."]):
    a, b = [(0, 1), (2, 3), (4, 5)][k]
    out(f"p09_six_lines_{k + 2}", page(
        count(k + 2) + f'<div class="d" style="position:absolute;left:72px;right:72px;top:170px;font-size:84px">{head}</div>'
        + swap(330, *R[a]) + swap(740, *R[b]) + foot()))
html = io6.build("ink").replace("Six lines to swap.", "All six, to save.")
out("p09_six_lines_5", html.replace('<div class="c d"', count(5, CREAM) + '<div class="c d"', 1))

if __name__ == "__main__":
    jf = os.path.join(TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
