"""The resume builder Reel for Sat Jan 23 (HQ, Dec 24): rendered again from today's source, which spells resume with no accent,
with a pink cover held for the first second (Buffer thumbnailOffset 500).

2027-01/wk04/p03_resume_cover_pink_grid.png   2026-11/wk48/p03_resume_reel_v5.mp4   2026-11/wk48/p03_resume_reel_v5_cover.mp4
Run from repo root: python3 2027-01/wk04/build_resume_reel.py
"""
import importlib.util, json, os, subprocess, sys
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))


def load(name, path):
    s = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


bc = load("build_covers", "2026-11/build_covers.py")
w48 = load("build48", "2026-11/wk48/build.py")
bc.jobs.clear()
g = "pink"
bc.out("p03_resume_cover", "wk48", g,
       bc.dial(880, 1480, 420, g) + bc.stk("Free resume builder", bc.WHITE, 72, 290)
       + bc.head("Tailor your resume to one job.", 410, 150)
       + bc.head('<span class="fill">No account.</span>', 1010, 120)
       + bc.at(80, 1170, bc.tick("thinking", 320), right=True)
       + bc.spark(900, 330, 70, bc.WHITE) + bc.spark(140, 1330, 44, bc.MINT)
       + bc.foot_g(g, bottom=290), 1920)
cover = os.path.join(WK, "p03_resume_cover_pink_grid.png")
bc.jobs[0]["png"] = cover
jf = os.path.join(bc.TMP, "jobs.json"); json.dump(bc.jobs, open(jf, "w"))
subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)

v5 = os.path.join(ROOT, "2026-11/wk48/p03_resume_reel_v5.mp4")
w48.make_reel(w48.rb(end_fix=True), v5, os.path.join(w48.TMP, "rb5"))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "1", "-i", cover,
                "-f", "lavfi", "-t", "1", "-i", "anullsrc=r=44100:cl=stereo", "-i", v5, "-filter_complex",
                "[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[2:v]setsar=1[v];[c][1:a][v][2:a]concat=n=2:v=1:a=1[ov][oa]",
                "-map", "[ov]", "-map", "[oa]", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "18",
                "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart",
                "-map_metadata", "-1", v5.replace(".mp4", "_cover.mp4")], check=True)
