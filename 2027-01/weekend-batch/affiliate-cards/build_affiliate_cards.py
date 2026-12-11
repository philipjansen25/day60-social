"""Image cards for the three affiliate LinkedIn posts (HQ's weekend batch, Dec 11, item 4).

Words: Ads & Launch (they own the affiliate kit; drafts until Philip reads them Wed Dec 16). Headline and one line
under it, nothing else on the card. No partner or affiliate name anywhere. No promise of a job, interview, offer or
reply; no income figure; no "finds", "names" or "work email"; the only price is "Under $3 a day" on card 3.
Tick appears as drawn in the design system and never as if he sends messages. Lime is never text.

Two sizes each: 1080x1350 (portrait, the feed size in playbook §9b) and 1200x627 (LinkedIn's link-share size).

Run from repo root: python3 2027-01/weekend-batch/affiliate-cards/build_affiliate_cards.py
"""
import json, os, subprocess, sys, tempfile
OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(OUT)))
sys.path.insert(0, os.path.join(ROOT, "design-system"))
from grounds import *  # noqa

TMP = tempfile.mkdtemp(prefix="affcards_")


def person(x, y, s, fill, line):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{s}" height="{s}" viewBox="0 0 100 100">'
            f'<rect x="4" y="4" width="92" height="92" rx="22" fill="{fill}" stroke="{line}" stroke-width="5"/>'
            f'<circle cx="50" cy="40" r="15" fill="none" stroke="{line}" stroke-width="6"/>'
            f'<path d="M24 80 C28 62, 72 62, 76 80" fill="none" stroke="{line}" stroke-width="6" stroke-linecap="round"/></svg>')


CARDS = [
    {"key": "a1_problem", "g": "cobalt", "head": "Stop sending more applications.",
     "sub": "Reach the four people closest to the hire.", "art": "people"},
    {"key": "a2_notabot", "g": "pink", "head": "Not an auto-apply bot.",
     "sub": "You send every message.", "art": "tick"},
    {"key": "a3_method", "g": "mint", "head": "One good note to the right person.",
     "sub": "60 days. Under $3 a day.", "art": "dial"},
]


def art(c, x, y, scale):
    g = c["g"]; txt = GROUNDS[g]["text"]
    if c["art"] == "people":
        s = int(150 * scale); gap = int(26 * scale)
        return "".join(person(x + i * (s + gap), y, s, CREAM if i else LIME, INK) for i in range(4))
    if c["art"] == "tick":
        return f'<div style="position:absolute;left:{x}px;top:{y}px">{tick("thinking", int(260 * scale))}</div>'
    r = int(150 * scale)
    return dial(x + r, y + r, r, g)


def portrait(c):
    g = c["g"]; txt = GROUNDS[g]["text"]
    body = (f'<div class="c d" style="position:absolute;left:72px;top:190px;width:900px;font-size:96px;line-height:1.02;color:{txt}">{c["head"]}</div>'
            f'<div class="c" style="position:absolute;left:72px;top:{560 if len(c["head"]) > 26 else 450}px;width:900px;font-size:44px;font-weight:700;line-height:1.2;color:{txt}">{c["sub"]}</div>'
            + art(c, 72 if c["art"] != "tick" else 640, 760 if c["art"] != "tick" else 690, 1.3)
            + foot_g(g))
    return cover_page(body, g)


def landscape(c):
    g = c["g"]; txt = GROUNDS[g]["text"]
    body = (f'<div class="c d" style="position:absolute;left:64px;top:70px;width:{640 if c["art"] != "people" else 1060}px;font-size:{64 if c["art"] != "people" else 66}px;line-height:1.04;color:{txt}">{c["head"]}</div>'
            f'<div class="c" style="position:absolute;left:64px;top:{300 if c["art"] != "people" else 170}px;width:640px;font-size:32px;font-weight:700;line-height:1.25;color:{txt}">{c["sub"]}</div>'
            + (art(c, 64, 300, 0.78) if c["art"] == "people" else art(c, 820 if c["art"] == "tick" else 840, 120 if c["art"] == "tick" else 150, 0.95))
            + foot_g(g, bottom=36))
    return cover_page(body, g, 1200, 627)


if __name__ == "__main__":
    jobs = []
    for c in CARDS:
        for tag, html, w, h in (("1080x1350", portrait(c), 1080, 1350), ("1200x627", landscape(c), 1200, 627)):
            p = os.path.join(TMP, f"{c['key']}_{tag}.html"); open(p, "w").write(html)
            jobs.append({"html": p, "png": os.path.join(OUT, f"{c['key']}_{tag}.png"), "w": w, "h": h})
    jf = os.path.join(TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
