"""p14_ext_steps_1-5 numbered 1/5 to 5/5 for 2026-w46-IG5-r2, which runs without slide 6 (HQ, Dec 24).
Same words and art as build_ext.py and build_covers.py; only the page count changes. New files, old ones stay.

Run from repo root: python3 2026-11/wk46/build_ext5.py
"""
import json, os, subprocess, sys, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [WK, os.path.dirname(WK)]
import build_covers, build_ext  # noqa: E402

TMP = tempfile.mkdtemp(prefix="ext5_")
want = [(build_covers.jobs, "p14_ext_steps_1_mint")] + [(build_ext.jobs, f"p14_ext_steps_{i}") for i in range(2, 6)]
jobs = []
for i, (src, name) in enumerate(want, 1):
    j = next(j for j in src if os.path.basename(j["png"]) == name + ".png")
    html = open(j["html"]).read()
    assert html.count(f">{i}/6<") == 1, name
    p = os.path.join(TMP, name + ".html")
    open(p, "w").write(html.replace(f">{i}/6<", f">{i}/5<"))
    jobs.append({**j, "html": p, "png": os.path.join(WK, name + "_of5_safe.png")})
jf = os.path.join(TMP, "jobs.json")
json.dump(jobs, open(jf, "w"))
subprocess.run(["node", os.path.join(build_ext.ROOT, "templates", "render_many.js"), jf], check=True)
