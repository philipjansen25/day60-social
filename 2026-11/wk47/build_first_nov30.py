"""Nov 30 fixes to week 47's first-action art (HQ, Nov 30), as new files; the old ones stay in the repo.

p05_first_job_3_v3_safe.png  step 2: "Get your 4 people." (was "Meet"), and each row says
                             "Work email when Day60 can find one" (was "Verified work email" on all four)
p05_first_job_4_v3_safe.png  step 3: the same email line on Maya's row
p04_red_pen_reel_v3.mp4      the red pen Reel rendered again from today's source: its example message
                             says "resume", not the accented spelling the v2 file still showed (Philip, Nov 25)

Run from repo root: python3 2026-11/wk47/build_first_nov30.py
"""
import importlib.util, os, sys
WK = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("build_first", os.path.join(WK, "build_first.py"))
bf = importlib.util.module_from_spec(spec); spec.loader.exec_module(bf)

NEW = {"p05_first_job_3": "p05_first_job_3_v3_safe", "p05_first_job_4": "p05_first_job_4_v3_safe"}
jobs = []
for name, html in bf.fj_slides():
    if name in NEW:
        p = os.path.join(bf.TMP, NEW[name] + ".html"); open(p, "w").write(html)
        jobs.append({"html": p, "png": os.path.join(WK, NEW[name] + ".png"), "w": 1080, "h": 1350})
assert len(jobs) == 2
bf.render(jobs, bf.TMP)
bf.make_reel(bf.REDPEN, os.path.join(WK, "p04_red_pen_reel_v3.mp4"), os.path.join(bf.TMP, "redpen"))
