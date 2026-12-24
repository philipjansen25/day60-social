"""p05_first_job_2 to 5 numbered 2 / 5 to 5 / 5 for 2026-w47-IG-firstjob-r2, which runs without slide 6 (Dec 24).
Same words and art; only the page count changes. Slide 1 has no number. New files, old ones stay.

Run from repo root: python3 2026-11/wk47/build_first5.py
"""
import importlib.util, os
WK = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("build_first", os.path.join(WK, "build_first.py"))
bf = importlib.util.module_from_spec(spec); spec.loader.exec_module(bf)

slides = dict(bf.fj_slides())
jobs = []
for i in range(2, 6):
    html = slides[f"p05_first_job_{i}"]
    assert html.count(f">{i} / 6<") == 1, i
    p = os.path.join(bf.TMP, f"fj{i}_of5.html")
    open(p, "w").write(html.replace(f">{i} / 6<", f">{i} / 5<"))
    jobs.append({"html": p, "png": os.path.join(WK, f"p05_first_job_{i}_of5_safe.png"), "w": 1080, "h": 1350})
bf.render(jobs, bf.TMP)
