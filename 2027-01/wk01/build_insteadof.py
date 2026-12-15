"""Instead of / Write card (HQ, Wed Dec 2, from a short video Philip sent; format reference in playbook §4).

2027-01/wk01/p06_insteadof_cobalt.png 1080x1350   FB-instead Tue Jan 5 (IG-instead used it until Dec 15)
2027-01/wk01/p06_insteadof_ink.png    1080x1350   IG-instead Mon Jan 4 (Dec 15, HQ: same words on ink, grid fix)

Two columns: "Instead of" (the weak line, struck through in red pen) and "Write" (what to write). Never "amateur"
and "pro": the joke is never on the job seeker. Six rows, 2 to 6 words a side, each from the Day60 method or one of
Tick's checks (HQ's examples, Dec 2). No promise: the right column is what to write, never "gets replies".
One lime element (the "Write" label, a fill with ink text); lime is never text. Red pen = CORAL_TEXT, decoration only.
Grid: Jan 1 pink, Jan 2 lime, Jan 3 mint, so Jan 4 was cobalt; Jan 5 (IG-varplan) turned out cobalt too, so from
Dec 15 Instagram uses the ink copy (any four in a row differ; HQ approved, Dec 15). Facebook keeps the cobalt copy.
No "Link in bio" on the card, so Facebook uses it as it is.

Run from repo root: python3 2027-01/wk01/build_insteadof.py [cobalt|ink, default both]
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))
sys.path.insert(0, os.path.join(ROOT, "design-system"))
from grounds import *  # noqa

TMP = tempfile.mkdtemp(prefix="insteadof_")
ROWS = [
    ("I hope this finds you well", "A dated fact about them"),
    ("Let me know if you're free", "Tue or Wed, 15 minutes?"),
    ("Just following up", "One new reason to write"),
    ("I'm passionate about…", "One result, with a number"),
    ("To whom it may concern", "Their first name"),
    ("Sorry to bother you", "Cut it."),
]


def row(i, left, right):
    top = 0 if i == 0 else 22
    line = f"border-top:3px solid {MUTED};padding-top:22px;" if i else ""
    return (f'<div style="display:flex;gap:28px;margin-top:{top}px;{line}align-items:center">'
            f'<div style="width:410px;font-size:31px;line-height:1.2;color:{MUTED_TEXT};text-decoration:line-through;'
            f'text-decoration-color:{CORAL_TEXT};text-decoration-thickness:5px">{left}</div>'
            f'<div style="width:410px;font-size:34px;line-height:1.18;font-weight:700">{right}</div></div>')


def build(g):
    txt = GROUNDS[g]["text"]
    rows = "".join(row(i, l, r) for i, (l, r) in enumerate(ROWS))
    card = (f'<div class="card" style="position:absolute;left:72px;top:330px;width:920px;padding:34px 40px 38px">'
            f'<div style="display:flex;gap:28px;margin-bottom:26px">'
            f'<div style="width:410px"><span class="sticker" style="background:{PINK};font-size:26px">Instead of</span></div>'
            f'<div style="width:410px"><span class="sticker" style="background:{LIME};font-size:26px">Write</span></div></div>'
            f'{rows}</div>')
    body = (f'<div class="c d" style="position:absolute;left:72px;top:160px;width:900px;font-size:96px;color:{txt}">Six lines to swap.</div>'
            + card
            + f'<div class="c" style="position:absolute;left:72px;top:1118px;font-size:38px;font-weight:700;color:{txt}">Save this for your next note.</div>'
            + spark(960, 200, 52, WHITE) + spark(1010, 290, 30, PINK)
            + foot_g(g))
    return cover_page(body, g)


if __name__ == "__main__":
    jobs = []
    for g in (sys.argv[1:] or ["cobalt", "ink"]):
        p = os.path.join(TMP, f"p06_insteadof_{g}.html"); open(p, "w").write(build(g))
        jobs.append({"html": p, "png": os.path.join(WK, f"p06_insteadof_{g}.png"), "w": 1080, "h": 1350})
    jf = os.path.join(TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
