"""TikTok cuts of the approved silent Reels: evergreen/tiktok/tt_*.mp4 (1080x1920, 30 fps, music in the file).

TikTok puts its tabs over the top, its buttons down the right side and the caption along the bottom, so each scene is
scaled to 84% and moved up and left: words and Tick stay inside x 48 to 900 and y 150 to 1550. The footer goes (it
would sit under the caption) and the end scene says "getday60.com" in place of "Link in bio".
Six lines to swap is made from the approved carousel's five slides. The only new words: "Free tool" on
the resume video's last scene, where "Link in bio" was.

Run from the repo root: python3 evergreen/build_tiktok.py [name ...]
"""
import importlib.util, os, re, sys, tempfile
EV = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(EV)
sys.path[:0] = [os.path.join(ROOT, "design-system"), os.path.join(ROOT, "scripts")]
import music  # noqa
import reel  # noqa


def load(name, path):
    s = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


SCALE, DX, DY = 0.84, 6, 82


def fit(html):
    """Scale the scene's content on its own ground; drop the footer; no "Link in bio"."""
    html = re.sub(r"(<div class=\"c\" style=\"[^\"]*\">)", r'\1<div class="tt">', html, count=1)
    html = html.replace("</div></body>", "</div></div></body>")
    css = (f".tt{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;"
           f"transform:translate({DX}px,{DY}px) scale({SCALE})}} .foot{{display:none!important}}")
    html = html.replace("</style>", css + "</style>", 1)
    return html.replace("Link in bio", "getday60.com")


def slide(path, ground):
    """One 1080x1350 carousel slide, whole, on its own ground."""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
            f'<div style="position:relative;width:1080px;height:1920px;background:{ground};overflow:hidden">'
            f'<img src="file://{os.path.join(ROOT, path)}" style="position:absolute;left:-60px;top:190px;width:972px"></div></body></html>')


def scenes():
    how = load("how", "2026-11/wk46/build_how_reel.py")
    w47 = load("w47", "2026-11/wk47/build_first.py")
    w48 = load("w48", "2026-11/wk48/build.py")
    six = [("2027-01/wk01/p09_six_lines_%d.png" % i, s) for i, s in ((1, 2.6), (2, 3.6), (3, 3.6), (4, 3.6), (5, 4.6))]
    from PIL import Image
    ground = lambda p: "#%02x%02x%02x" % Image.open(os.path.join(ROOT, p)).convert("RGB").getpixel((5, 5))
    return {
        "how": how.SCENES, "onelink": w48.onelink("getday60.com"), "onejob": w47.ONEJOB,
        "redpen": w47.REDPEN, "resume": w48.rb(end_fix=True),
        "sixlines": [("s%d" % i, slide(p, ground(p)), s) for i, (p, s) in enumerate(six)],
    }


if __name__ == "__main__":
    want = sys.argv[1:]
    for j, (name, sc) in enumerate(scenes().items()):
        if want and name not in want:
            continue
        done = [(n, h if name == "sixlines" else fit(h), d) for n, h, d in sc]
        if name == "resume":  # its last scene already names the resume builder's address
            done = [(n, h.replace(">getday60.com</span>", ">Free tool</span>") if n == "rb_end" else h, d) for n, h, d in done]
        out = os.path.join(EV, "tiktok", f"tt_{name}.mp4")
        reel.make_reel(done, out, tempfile.mkdtemp())
        music.add(out, list(music.TRACKS)[j % len(music.TRACKS)], out)  # neighbors differ; stops if the result is silent
