"""DRAFT for Phil (HQ, Dec 24): "a process you can run again", 5-slide Instagram carousel. Not approved, not in library.json.
Run from repo root: python3 2027-01/wk02/build_process.py
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(WK), "wk01"))
import build_carousels as bc
from grounds import *  # noqa
bc.jobs.clear(); bc.WK = WK
out, count, box, tk, F = bc.out, bc.count, bc.box, bc.tk, bc.F


def steps(slide, a, b, pose):
    def block(top, n, head, line):
        return (f'<div class="step d" style="position:absolute;left:72px;top:{top}px">{n}</div>'
                f'<div class="d" style="position:absolute;left:230px;right:72px;top:{top + 6}px;font-size:80px">{head}</div>'
                f'<div style="position:absolute;left:232px;width:700px;top:{top + 200}px;font-size:42px;font-weight:600;line-height:1.3">{line}</div>')
    out(f"p12_process_{slide}", page(count(slide) + block(200, *a) + (block(640, *b) if b else "") + foot()))


out("p12_process_1", cover_page(
    f'<div style="position:absolute;left:72px;top:72px"><span class="sticker" style="background:{PINK};font-size:30px">Your job search</span></div>'
    f'<div class="d" style="position:absolute;left:72px;right:72px;top:200px;font-size:140px;color:{CREAM}">Five steps you can run again.</div>'
    + box(850, "Once for this job. Again for the next one.", 600) + tk("running", 800)
    + spark(930, 90, 60, PINK) + spark(1000, 190, 34, MINT) + foot_g("ink"), "ink"))
steps(2, (1, "Pick a job you&rsquo;d take.", "Read the whole posting. Write down one problem that team has."),
      (2, "Find the 4 people closest to the hire.", "The hiring manager, their boss, someone on the team, the recruiter."), "pointing")
steps(3, (3, "Write each one<br>a short note.", "One thing about their team. One line of proof. One easy question."),
      (4, "Follow up, with something new.", "Once on day 2, once on day 7.<br>Then stop."), "waving")
out("p12_process_4", page(count(4)
    + '<div class="step d" style="position:absolute;left:72px;top:200px">5</div>'
    + '<div class="d" style="position:absolute;left:230px;right:72px;top:206px;font-size:80px">Prepare for the conversation.</div>'
    + box(560, "Three things to bring:<br>1. What their team is working on<br>2. A result you can explain<br>" + f"3. {F('A question about the work')}", 936)
    + tk("pointing", 880, 260) + foot()))
rows = "".join(f'<div style="margin-top:{0 if i == 1 else 14}px">{i}. {t}</div>' for i, t in enumerate(
    ["Pick a job", "Find the 4 people", "Write to each one", "Follow up", "Prepare"], 1))
out("p12_process_5", page(count(5)
    + f'<div class="d" style="position:absolute;left:72px;right:72px;top:170px;font-size:104px">Next job?<br>Back to {F("step 1.")}</div>'
    + box(480, rows, 560) + tk("celebrating", 520)
    + '<div style="position:absolute;left:76px;top:980px;width:900px;font-size:46px;font-weight:700;line-height:1.28">'
      'A good coach helps.<br>The process is still yours.</div>' + foot()))
if __name__ == "__main__":
    jf = os.path.join(bc.TMP, "p.json"); json.dump(bc.jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(bc.ROOT, "templates", "render_many.js"), jf], check=True)
