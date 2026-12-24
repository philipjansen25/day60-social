"""p02_resume_builder_2 to 5 numbered 2 / 5 to 5 / 5 for 2026-w47-IG-resume-r2, which runs without slide 6 (Dec 24).
Same words and art; only the page count changes. Slide 1 has no number. New files, old ones stay.

Run from repo root: python3 2026-11/wk47/build_resume5.py
"""
import importlib.util, json, os, subprocess, tempfile
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))
spec = importlib.util.spec_from_file_location("build_resume", os.path.join(WK, "build_resume.py"))
br = importlib.util.module_from_spec(spec); spec.loader.exec_module(br)

TMP = tempfile.mkdtemp(prefix="rb5_")
src = {os.path.basename(j["png"])[:-4]: j for j in br.jobs}
jobs = []
for i in range(2, 6):
    j = src[f"p02_resume_builder_{i}"]
    html = open(j["html"]).read()
    assert html.count(f">{i} / 6<") == 1, i
    p = os.path.join(TMP, f"{i}.html")
    open(p, "w").write(html.replace(f">{i} / 6<", f">{i} / 5<"))
    jobs.append({**j, "html": p, "png": os.path.join(WK, f"p02_resume_builder_{i}_of5_safe.png")})
jf = os.path.join(TMP, "jobs.json")
json.dump(jobs, open(jf, "w"))
subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
