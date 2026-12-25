"""How it works Reel, new opening scene: "Meet the 4 people closest to the hire." (HQ, Dec 25: the recruiter and a teammate don't decide.)

Every other scene comes unchanged from 2026-11/wk46/build_how_reel.py. The opening scene is also the cover (thumbnailOffset 500).
Run from the repo root: python3 2027-01/wk01/build_how_reel_v2.py
"""
import json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "2026-11", "wk46"))
import build_how_reel as b  # noqa: E402

OUT = os.path.join(ROOT, "2027-01", "wk01", "p10_how_it_works_reel_v2.mp4")
COVER = os.path.join(ROOT, "2027-01", "wk01", "p10_how_it_works_cover_cream_v2.png")
OLD = 'Meet the <span class="fill" style="white-space:nowrap">4 people</span> who decide.</div>'
NEW = 'Meet the <span class="fill" style="white-space:nowrap">4 people</span><br>closest to<br>the hire.</div>'
hook = b.s_hook()
assert OLD in hook and "font-size:150px" in hook
hook = hook.replace(OLD, NEW).replace("font-size:150px", "font-size:146px")
for a, c in ((b.spark(880, 260, 80), b.spark(900, 190, 80)), ("top:1050px", "top:1100px")):  # keep the star off the headline, Tick clear of it
    assert a in hook
    hook = hook.replace(a, c)
scenes = [("hook", hook, 2.8)] + b.SCENES[1:]

with tempfile.TemporaryDirectory() as tmp:
    jobs = []
    for name, html, _ in scenes:
        p = os.path.join(tmp, name + ".html")
        open(p, "w").write(html)
        jobs.append({"html": p, "png": os.path.join(tmp, name + ".png"), "w": b.W, "h": b.H})
    json.dump(jobs, open(os.path.join(tmp, "jobs.json"), "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), os.path.join(tmp, "jobs.json")], check=True)
    with open(os.path.join(tmp, "list.txt"), "w") as f:
        for name, _, d in scenes:
            f.write(f"file '{name}.png'\nduration {d}\n")
        f.write(f"file '{scenes[-1][0]}.png'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20",
                    "-c:a", "aac", "-shortest", "-movflags", "+faststart", OUT], check=True)
    shutil.copy(os.path.join(tmp, "hook.png"), COVER)
print(OUT)
