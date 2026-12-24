"""The "proven process you run yourself" series (Phil, Dec 24, via HQ). Approved by HQ (Dec 24). Not in library.json yet. No dates here.

process_google_1..4   Instagram carousel    process_onepage_1..3  Instagram carousel
process_coach, process_salesperson          Facebook cards
"Proven" only appears beside its proof: Phil's own job search (playbook, "Proven").
Run from repo root: python3 evergreen/build_process_series.py
"""
import json, os, subprocess, sys
EVG = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(EVG), "2027-01", "wk01"))
sys.path.insert(0, EVG)
import build_carousels as bc
import build_cards as ev
from grounds import *  # noqa
bc.jobs.clear(); ev.b.jobs.clear(); bc.WK = EVG
out, box, tk, F, card = bc.out, bc.box, bc.tk, bc.F, ev.b.card


def n(i, total):
    return f'<div style="position:absolute;right:72px;top:84px;font-size:32px;font-weight:700;color:{MUTED_TEXT}">{i} / {total}</div>'


def head(top, size, t, color=INK):
    return f'<div class="d" style="position:absolute;left:72px;right:72px;top:{top}px;font-size:{size}px;color:{color}">{t}</div>'


def sticker(t, bg):
    return f'<div style="position:absolute;left:72px;top:72px"><span class="sticker" style="background:{bg};font-size:30px">{t}</span></div>'


def text(top, size, t, w=936):
    return f'<div style="position:absolute;left:74px;width:{w}px;top:{top}px;font-size:{size}px;font-weight:700;line-height:1.3">{t}</div>'


# ---- Phil's Google story
out("process_google_1", cover_page(
    sticker("Phil&rsquo;s own search", WHITE) + head(200, 150, "Four<br>applications<br>to Google.")
    + box(800, "The one that worked<br>ran on a process.", 600) + tk("running", 770)
    + spark(930, 90, 60, WHITE) + spark(1000, 190, 34, INK) + foot_g("coral"), "coral"))
sq = "".join(
    f'<div class="card" style="width:210px;height:210px;display:flex;align-items:center;justify-content:center;font-size:110px;'
    f'background:{LIME if i == 4 else WHITE};color:{INK if i == 4 else MUTED_TEXT}"><span class="d">{i}</span></div>' for i in range(1, 5))
out("process_google_2", page(n(2, 4) + head(170, 120, "One. Two. Three.<br>Then the fourth.")
    + f'<div style="position:absolute;left:72px;top:530px;display:flex;gap:32px">{sq}</div>'
    + text(830, 50, "It took Phil four applications to get hired at Google.", 600) + tk("celebrating", 810, 270) + foot()))
rows = "".join(f'<div style="margin-top:{0 if i == 1 else 16}px">{i}. {t}</div>' for i, t in enumerate(
    ["Pick the job", "Find the 4 people closest to the hire", "Write each one a short note", "Follow up on day 2 and day 7",
     "Prepare for the conversation"], 1))
out("process_google_3", page(n(3, 4) + head(170, 112, f"<span style='position:relative;z-index:1'>The process,</span><br>{F('step by step.')}")
    + box(500, rows, 936) + tk("pointing", 960, 210) + foot()))
out("process_google_4", page(n(4, 4) + head(170, 104, "A proven process.<br>Phil ran it on his<br>own job search.")
    + text(660, 46, "Yours will look different.<br>The method is the same.")
    + box(830, f'<div class="lbl" style="font-size:28px;color:{MUTED_TEXT};margin-bottom:12px">Today</div>'
               "Think of a company that said no.<br>Is there a new job open there?", 760) + tk("waving", 900, 170) + foot()))

# ---- One page for one job, to print or copy
line = f'<span style="flex:1;border-bottom:4px solid {INK};margin-bottom:8px"></span>'


def sheet(job, prob, people, bring):
    lab = lambda t: f'<div class="lbl" style="font-size:26px;color:{MUTED_TEXT};margin:26px 0 6px">{t}</div>'
    val = lambda k, v: (f'<div style="display:flex;gap:18px;align-items:flex-end;height:64px;white-space:nowrap">'
                        + (f"<span>{k}</span>" if k else "") + (f"<span>{v}</span>" if v else line) + "</div>")
    days = lambda ds: "".join(f'<span style="display:inline-block;width:54px;height:40px;border:4px solid {INK};border-radius:8px;'
                              f'text-align:center;line-height:32px;font-size:30px">{"&#10003;" if d else ""}</span>' for d in ds)
    ppl = "".join(f'<div style="display:flex;gap:14px;align-items:flex-end;height:74px;white-space:nowrap"><span style="flex:none;width:270px">{r}</span>'
                  + (f'<span style="flex:1">{v}</span>' if v else line) + f'<span style="display:flex;gap:26px">{days(d)}</span></div>'
                  for r, v, d in people)
    return ('<div class="card" style="position:absolute;left:72px;top:150px;width:936px;height:1010px;padding:8px 40px;background:#fff;'
            'font-size:36px;font-weight:700;line-height:1.3">'
            + lab("1. The job") + val("", job) + lab("One problem that team has") + val("", prob)
            + f'<div style="display:flex;justify-content:space-between">{lab("2 to 4. The people, and the day you write")}'
              f'<div class="lbl" style="font-size:24px;color:{MUTED_TEXT};margin:28px 0 6px;display:flex;gap:26px">'
              + "".join(f'<span style="width:54px;text-align:center;white-space:nowrap">{d}</span>' for d in ("Day 0", "2", "7")) + "</div></div>"
            + ppl + lab("5. Bring to the conversation") + "".join(val(k, v) for k, v in bring) + "</div>")


R = ["Hiring manager", "Their boss", "On the team", "Recruiter"]
B = ["Their team:", "My result:", "My question:"]
out("process_onepage_1", cover_page(
    sticker("Print it or copy it", WHITE) + head(200, 190, "One page for one job.", WHITE)
    + box(850, "Phil ran this process on<br>his own job search.", 640) + tk("pointing", 800, 260)
    + spark(930, 90, 60, WHITE) + spark(1000, 190, 34, INK) + foot_g("cobalt"), "cobalt"))
out("process_onepage_2", page(text(76, 44, "Fill this in, by hand") + n(2, 3)
    + sheet("", "", [(r, "", (0, 0, 0)) for r in R], [(k, "") for k in B]) + foot()))
out("process_onepage_3", page(text(76, 44, "An invented example") + n(3, 3)
    + sheet("Account Executive, small software firm", "New market, no customers there yet",
            [(R[0], "Head of Sales", (1, 1, 0)), (R[1], "VP of Sales", (1, 1, 0)),
             (R[2], "Account Executive", (1, 0, 0)), (R[3], "Recruiter", (1, 0, 0))],
            [(B[0], "first 10 customers"), (B[1], "opened a region from zero"), (B[2], "who buys first?")]) + foot()))

# ---- Facebook cards
card("process_coach_cobalt", "cobalt", "Seeing a coach?", WHITE, "Bring your coach one page.", 124, "They can work with<br>what they can see.", 520,
     f"The job you want<br>The 4 people<br>The note you sent<br>{F('What came back')}", 680, "waving", 640, ev.sp("cobalt"))
card("process_salesperson_lime", "lime", "Know someone in sales?", WHITE, "Ask a salesperson how they do it.", 116, "Writing to strangers<br>is their job.", 500,
     f"&ldquo;How do you start with someone who&rsquo;s {F('never heard of you?')}&rdquo;", 690, "pointing", 640, ev.sp("lime"))

if __name__ == "__main__":
    jf = os.path.join(bc.TMP, "s.json"); json.dump(bc.jobs + ev.b.jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(bc.ROOT, "templates", "render_many.js"), jf], check=True)
