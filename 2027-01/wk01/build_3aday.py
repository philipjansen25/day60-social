"""The $3-a-day push (HQ, Mon Nov 30, from Philip's new prices: $179 sprint, $59 re-sprint from the paid launch;
the launch moved from Jan 5 to Tue Jan 12 and Product Hunt to Tue Jan 19, Philip via HQ, Dec 1; then to Mon Jan 11, Philip via HQ, Dec 2).
Drafts for HQ to review by Dec 11. Library only, not Buffer.

2027-01/wk01/p01_startfree_1-6.png   1080x1350  Sun Jan 10  "Free sprints end January 11. Start yours now and keep all 60 days."
  (slides 1, 5 and 6 name the date: their _v3 files say January 11, the _v2 files January 12, the first files January 5)
2027-01/wk01/p02_buys_1-6.png        1080x1350  Mon Jan 11  "What under $3 a day buys", Day 1 to Day 60
2027-01/wk01/p03_buys_reel.mp4       1080x1920  Wed Jan 13  the vertical cut of p02 for Instagram and Facebook Reels (TikTok later)
  v2 (HQ, Dec 1): p02_buys_2_v2.png and p03_buys_reel_v2.mp4 say "A verified work email when Day60 can find one."
  (was "finds one"). The first files stay in the repo; the cover (scene 1) didn't change, so p03_buys_reel_cover.png stays.
2027-01/wk01/p04_45min_1-6.png       1080x1350  Fri Jan 15  "What 45 minutes a day looks like", Day 1 to Day 60
product-hunt/01_hero_3aday.png       1270x760   Tue Jan 19  first gallery image, led by the line (approved by HQ Nov 30 with two fixes:
                                                            "Message the 4 people", "Work email when Day60 can find one")

Each carousel's slide 6 has a Facebook copy (_6_fb) that names getday60.com instead of "Link in bio".
The rules (HQ, Nov 30): the line is "60 days. Under $3 a day."; "$179, one time. No subscription." where there's room;
no price comparisons, no coffee lines. Facts only from playbook §1 and the paid launch plan.

Grid: Sun Jan 3 IG-readline, Mon coral, Tue lime, Wed mint (Reel cover), Thu IG-resume-r2 (cobalt), Fri ink.
One lime element per image; lime is never text.

Run from repo root: python3 2027-01/wk01/build_3aday.py
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))
sys.path.insert(0, os.path.join(ROOT, "design-system"))
from grounds import *  # noqa
from reel import make_reel  # noqa

TMP = tempfile.mkdtemp(prefix="3aday_")
jobs = []
N = 6
REEL = []  # (name, html, seconds) for the vertical cut of the "buys" carousel


def at(x, y, html, right=False):
    return f'<div style="position:absolute;{"right" if right else "left"}:{x}px;top:{y}px">{html}</div>'


def stk(text, bg, x, y, size=28):
    return at(x, y, f'<span class="sticker" style="background:{bg};font-size:{size}px">{text}</span>')


def counter(n, color=MUTED_TEXT):
    return f'<div style="position:absolute;right:72px;top:84px;font-size:30px;font-weight:700;color:{color}">{n} / {N}</div>'


def rows(items):
    return "".join(f'<div style="display:flex;align-items:center;gap:22px;margin-top:{0 if i == 0 else 20}px">'
                   f'{check(44)}<span>{t}</span></div>' for i, t in enumerate(items))


V2 = {"p02_buys_2": "p02_buys_2_v2",  # HQ, Dec 1: "when Day60 can find one"
      "p02_buys_5": "p02_buys_5_v2",  # HQ, Dec 12: "About 3 new jobs a week." (was "Up to 3 new jobs a day.")
      # HQ, Dec 2: the launch moved to January 12 (_v2), then to Monday, January 11 (_v3, Philip via HQ, Dec 2)
      "p01_startfree_1": "p01_startfree_1_v3", "p01_startfree_5": "p01_startfree_5_v3",
      "p01_startfree_6": "p01_startfree_6_v3", "p01_startfree_6_fb": "p01_startfree_6_fb_v3"}


def save(name, html, w=1080, h=1350):
    name = V2.get(name, name)
    p = os.path.join(TMP, name + ".html"); open(p, "w").write(html)
    out = os.path.join(ROOT, "product-hunt", name + ".png") if name.startswith("01_hero") else os.path.join(WK, name + ".png")
    jobs.append({"html": p, "png": out, "w": w, "h": h})


def vertical(body, bg, g=None):
    """The same 1080x1350 slide body, centered on a 1080x1920 frame (y 285 to 1635, inside the Reel's 240 to 1680)."""
    css = ground_css(g) if g else ""
    inner = f'<div style="position:absolute;left:0;top:285px;width:1080px;height:1350px">{body}</div>'
    return page(css + inner, 1080, 1920, bg)


# ---------- slide parts ----------
def cover(g, sticker_html, title_html, sub, pose, swipe_bg=None, n=1, title_size=124, sub_top=560, reel=False):
    btn_style = f'font-size:38px;padding:18px 34px;{"background:" + swipe_bg if swipe_bg else ""}'
    body = (dial(900, 1060, 380, g) + sticker_html
            + ("" if reel else counter(n, GROUNDS[g]["text"]))
            + f'<div class="d c" style="position:absolute;left:72px;right:72px;top:190px;font-size:{title_size}px">{title_html}</div>'
            + f'<div class="c" style="position:absolute;left:74px;top:{sub_top}px;width:600px;font-size:44px;font-weight:700;line-height:1.24">{sub}</div>'
            + ("" if reel else f'<div style="position:absolute;left:72px;top:{sub_top + 260}px"><span class="btn" style="{btn_style}">Swipe →</span></div>')
            + at(60, 700, tick(pose, 300), right=True)
            + spark(900, 110, 60, WHITE) + spark(990, 230, 36, INK)
            + foot_g(g))
    return body


def inner(n, label, label_bg, head, card_html, pose, small="", reel=False, head_size=96, card_top=650):
    body = (f'<div style="position:absolute;left:72px;top:72px"><span class="step d">0{n - 1}</span></div>'
            + ("" if reel else counter(n))
            + stk(label, label_bg, 72, 236)
            + f'<div class="d" style="position:absolute;left:72px;right:72px;top:330px;font-size:{head_size}px">{head}</div>'
            + f'<div class="card" style="position:absolute;left:72px;top:{card_top}px;width:760px;padding:34px 40px;'
              f'font-size:40px;font-weight:700;line-height:1.3">{card_html}</div>'
            + (f'<div style="position:absolute;left:74px;top:1080px;width:640px;font-size:32px;font-weight:600;color:{MUTED_TEXT}">{small}</div>' if small else "")
            + at(56, 960, tick(pose, 230), right=True)
            + foot())
    return body


def end(top_html, card_title, card_sub, cta, reel=False, top_size=104):
    body = (INK_KEYLINES + spark(900, 110, 60, LIME) + spark(960, 1000, 50, PINK)
            + ("" if reel else counter(N, D_MUTED_TEXT))
            + f'<div class="d" style="position:absolute;left:72px;top:170px;right:72px;font-size:{top_size}px;line-height:1.02;color:{CREAM}">{top_html}</div>'
            + f'<div class="card" style="position:absolute;left:72px;top:640px;padding:32px 40px;background:{CREAM};box-shadow:12px 12px 0 {LIME}">'
              f'<div class="d" style="font-size:60px">{card_title}</div><div style="font-size:36px;font-weight:700;margin-top:10px">{card_sub}</div></div>'
            + f'<div class="d" style="position:absolute;left:74px;top:940px;font-size:48px;color:{CREAM}">{cta}</div>'
            + f'<div style="position:absolute;right:80px;top:920px">{tick("celebrating", 220)}</div>'
            + foot(dark=True))
    return body


def carousel(stem, slides, fb_cta):
    """slides: [(kind, kwargs)]; writes stem_1..6, and stem_6_fb with the Facebook CTA."""
    for k, (kind, kw) in enumerate(slides, 1):
        if kind == "cover":
            g = kw["g"]
            save(f"{stem}_{k}", cover_page(cover(**kw), g))
        elif kind == "inner":
            save(f"{stem}_{k}", page(inner(k, **kw)))
        else:
            save(f"{stem}_{k}", page(end(**kw), bg=D_BG))
            save(f"{stem}_{k}_fb", page(end(**dict(kw, cta=fb_cta)), bg=D_BG))


FOUR = rows(["The hiring manager", "Their boss", "An internal champion", "The recruiter"])
FB_CTA = "Try one job free: getday60.com"

# ---------- C3 · Sun Jan 10 · Start free, keep all 60 days (coral) ----------
carousel("p01_startfree", [
    ("cover", dict(g="coral", sticker_html=stk("Before January 11", WHITE, 72, 72),
                   title_html='Free sprints end <span class="fill" style="white-space:nowrap">January 11.</span>',
                   sub="Start yours now and keep all 60 days.", pose="running", swipe_bg=WHITE)),
    ("inner", dict(label="Today", label_bg=PINK, head="Start a free sprint.",
                   card_html="Paste one job link. Day60 finds the 4 people closest to the hire.", pose="pointing")),
    ("inner", dict(label="Every day of it", label_bg=MINT, head="A short note to each, in your voice.",
                   card_html="Tick checks every draft. You send every message.", pose="waving")),
    ("inner", dict(label="When they're due", label_bg=PINK, head="Follow-ups. Then stop.",
                   card_html=rows(["Day 2: a connection note", "Day 7: one follow-up", "3 touches per person"]),
                   pose="thinking", small="Counted from your first note.")),
    ("inner", dict(label="From January 11", label_bg=MINT, head="A sprint is $179. Under $3 a day.",
                   card_html="A free sprint you start before then keeps all 60 days.", pose="waiting")),
    ("end", dict(top_html="Free sprints end January 11.", card_title="Start yours now", card_sub="and keep all 60 days.",
                 cta="Link in bio.")),
], "Start free: getday60.com")

# ---------- C1 · Mon Jan 11 · What under $3 a day buys (lime) ----------
BUYS = [
    ("cover", dict(g="lime", sticker_html=stk("60-day sprint", WHITE, 72, 72),
                   title_html='What <span class="fill" style="white-space:nowrap">under $3 a day</span> buys.',
                   sub="Day 1 to Day 60, in six slides.", pose="running", sub_top=660)),
    ("inner", dict(label="Day 1", label_bg=PINK, head="Paste a job link.",
                   card_html=(f'<div style="margin-bottom:22px">Day60 finds the 4 people closest to the hire:</div>{FOUR}'
                              f'<div style="margin-top:24px;font-size:28px;font-weight:600;color:{MUTED_TEXT}">'
                              f'A verified work email when Day60 can find one.</div>'),
                   pose="pointing", card_top=500)),
    ("inner", dict(label="Day 1", label_bg=MINT, head="A short note to each, in your voice.",
                   card_html=rows(["Tick checks every draft.", "You make it yours.", "You send every message."]), pose="waving",
                   small="Day60 never sends anything.")),
    ("inner", dict(label="When they're due", label_bg=PINK, head="Follow-ups. Then stop.",
                   card_html=rows(["Day 2: a connection note to the hiring manager", "Day 7: one follow-up",
                                   "3 touches per person, never more"]), pose="thinking", small="Counted from your first note.")),
    ("inner", dict(label="Each week", label_bg=MINT, head="About 3 new jobs a week.",  # HQ, Dec 12: the pace is about three new target jobs a week
                   card_html="Under 45 minutes a day, for 60 days.", pose="running")),
    ("end", dict(top_html="60 days.<br>Under $3 a day.", card_title="$179, one time.", card_sub="No subscription.",
                 cta="Try one job free. Link in bio.")),
]
carousel("p02_buys", BUYS, FB_CTA)

# ---------- the vertical cut of C1 (Reel cover on mint, so the grid doesn't run lime twice) ----------
for k, (kind, kw) in enumerate(BUYS, 1):
    if kind == "cover":
        kw = dict(kw, g="mint", reel=True)
        REEL.append((f"reel_{k}", vertical(cover(**kw), MINT, "mint"), 3.0))
    elif kind == "inner":
        REEL.append((f"reel_{k}", vertical(inner(k, reel=True, **kw), CREAM), 3.0))
    else:
        REEL.append((f"reel_{k}", vertical(end(reel=True, **kw), D_BG), 3.5))

# ---------- C2 · Fri Jan 15 · What 45 minutes a day looks like (ink cover) ----------
carousel("p04_45min", [
    ("cover", dict(g="ink", sticker_html=INK_KEYLINES + stk("Day 1 to Day 60", WHITE, 72, 72),
                   title_html="What 45 minutes a day looks like.",
                   sub="The same short routine, every day of the sprint.", pose="waiting", title_size=118, sub_top=600)),
    ("inner", dict(label="Pick", label_bg=PINK, head="One job you'd say yes to.",
                   card_html="Paste the link. Day60 finds the 4 people closest to the hire.", pose="pointing")),
    ("inner", dict(label="Read", label_bg=MINT, head="Each draft, out loud.",
                   card_html="Cut anything that sounds like a cover letter. Tick checks every draft.", pose="thinking")),
    ("inner", dict(label="Send", label_bg=PINK, head="The ones that are ready.",
                   card_html="You send every message. Day60 never sends anything.", pose="waving")),
    ("inner", dict(label="Follow up", label_bg=MINT, head="Only what's due.",
                   card_html="A connection note on day 2. One follow-up on day 7. Then stop.", pose="running")),
    ("end", dict(top_html="Under 45 minutes a day.<br>Under $3 a day.", card_title="$179 for 60 days.",
                 card_sub="One time. No subscription.", cta="Try one job free. Link in bio.", top_size=92)),
], FB_CTA)


# ---------- Product Hunt gallery image 1, led by the line (1270x760) ----------
ROLES = [("Hiring manager", "Maya Torres"), ("Their boss", "Chris Patel"),
         ("Internal champion", "Dana Kim"), ("Recruiter", "Sam Rivera")]   # invented, same as 01_hero.png


def role_card(x, y, w, h, role, name):
    return (f'<div class="card" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:20px 22px;'
            f'border-width:4px;border-radius:24px;box-shadow:8px 8px 0 {INK}">'
            f'<span class="sticker" style="background:{MUTED};font-size:15px;padding:6px 14px;border-width:3px;box-shadow:none;'
            f'letter-spacing:.06em;white-space:nowrap">{role}</span>'
            f'<div class="d" style="font-size:34px;margin-top:16px">{name}</div>'
            f'<div style="display:flex;gap:10px;align-items:center;margin-top:14px;font-size:19px;font-weight:700">'
            f'{check(28)}<span>Short note drafted</span></div>'
            f'<div style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:19px;font-weight:700">'
            f'{check(28)}<span>Work email when Day60 can find one</span></div></div>')


ph = (f'<div class="d" style="position:absolute;left:60px;top:64px;width:560px;font-size:76px">60 days.<br>'
      f'<span class="fill" style="white-space:nowrap">Under $3 a day.</span></div>'
      + f'<div class="d" style="position:absolute;left:62px;top:262px;width:540px;font-size:34px">$179, one time. No subscription.</div>'
      + f'<div style="position:absolute;left:62px;top:326px;width:420px;font-size:24px;font-weight:600;line-height:1.35">'
        f'Paste a job link. Message the 4 people closest to the hire. A short note to each, in your voice.</div>'
      + f'<div style="position:absolute;left:60px;top:462px"><span class="sticker" style="background:{MINT};font-size:21px;'
        f'padding:9px 20px;border-width:3px">You send every message</span></div>'
      + f'<div style="position:absolute;left:470px;top:440px">{tick("pointing", 140)}</div>'
      + "".join(role_card(640 + (k % 2) * 296, 70 + (k // 2) * 246, 274, 224, r, n) for k, (r, n) in enumerate(ROLES))
      + f'<div style="position:absolute;left:642px;top:572px;font-size:18px;font-weight:700;color:{MUTED_TEXT}">'
        f'Illustrative example · invented names</div>'
      + spark(1196, 24, 34) + spark(1150, 612, 26, MINT)
      + f'<div class="logo d" style="position:absolute;left:60px;bottom:34px;font-size:38px;gap:14px">{tick("waving", 44)}Day60</div>'
      + f'<div class="url" style="position:absolute;right:60px;bottom:44px;font-size:26px">getday60.com</div>')
save("01_hero_3aday", page(ph, 1270, 760), 1270, 760)

if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]  # e.g. 01_hero_3aday: render just those; add --reel for the Reel too
    if only:
        jobs = [j for j in jobs if os.path.basename(j["png"])[:-4] in only]
    jf = os.path.join(TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
    if only and "--reel" not in sys.argv:
        sys.exit(0)
    make_reel(REEL, os.path.join(WK, "p03_buys_reel_v3.mp4"), os.path.join(TMP, "reel"))  # v3 (HQ, Dec 12): scene 5 says "About 3 new jobs a week."
    import shutil
    # scene 1 (the cover) is unchanged since Nov 30, so p03_buys_reel_cover.png and its cover record stay as they are;
    # frame 2 is the one that changed (Dec 1)
    shutil.copy(os.path.join(TMP, "reel", "reel_5.png"), os.path.join(WK, "p03_buys_reel_5_v3.png"))  # Dec 12: frame 5 is the one that changed
