#!/usr/bin/env python3
"""Music for our videos, and the check that a video isn't silent (Phil, Dec 25; playbook, TikTok).

  python3 scripts/music.py add <video.mp4> <track> <out.mp4>   put a track under the video (picture copied, not re-encoded)
  python3 scripts/music.py check <video.mp4> ...               fail on a missing or silent audio track
  python3 scripts/music.py tracks                              list the tracks

Tracks come from archive.org's "freepd" item, upbeat folder. Each file must say CC0 or public domain in its own tags,
or this script stops. The music files stay out of the repo; they are kept in ~/.cache/day60-music.
"""
import os, re, subprocess, sys, tempfile, urllib.parse, urllib.request

TRACKS = {"funshine": ("Funshine", "Kevin MacLeod"), "pickled-pink": ("Pickled Pink", "Kevin MacLeod"),
          "just-like-that": ("And Just Like That", "Bryan Teoh"), "inventing-flight": ("Inventing Flight", "Bryan Teoh"),
          "page-to-practice": ("From Page to Practice", "Bryan Teoh")}
CACHE = os.path.expanduser("~/.cache/day60-music")
SILENT = -30.0  # dB, max volume (HQ, Dec 25)
LUFS = -16


def run(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True)


def secs(f):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f).stdout)


def fetch(track):
    title, artist = TRACKS[track]
    f = os.path.join(CACHE, track + ".mp3")
    if not os.path.exists(f):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen("https://archive.org/download/freepd/upbeat/" + urllib.parse.quote(title + ".mp3"), timeout=60) as r:
            data = r.read()
        open(f + ".part", "wb").write(data)
        os.replace(f + ".part", f)
    tags = run("ffprobe", "-v", "error", "-show_entries", "format_tags=title,artist,comment", "-of", "default=nw=1", f).stdout
    if title not in tags or artist not in tags or not re.search(r"\bCC0\b|public domain", tags, re.I):
        raise SystemExit(f"{track}: the file's own tags don't say CC0 or public domain; don't use it\n{tags}")
    return f


def max_volume(f):
    """Loudest point in dB, or None when there is no audio track."""
    if not run("ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", f).stdout.strip():
        return None
    m = re.search(r"max_volume: (-?[\d.]+|-inf) dB", run("ffmpeg", "-hide_banner", "-i", f, "-map", "0:a:0", "-af", "volumedetect", "-f", "null", "-").stderr)
    return float(m.group(1)) if m else None


def problem(f):
    v = max_volume(f)
    if v is None:
        return "no audio track"
    return f"silent (max volume {v} dB, needs {SILENT:g} or louder)" if v < SILENT else None


def add(video, track, out):
    d = secs(video)
    fade = f"atrim=0:{d},afade=t=in:d=0.3,afade=t=out:st={max(d - 1.5, 0)}:d=1.5"
    log = run("ffmpeg", "-hide_banner", "-stream_loop", "-1", "-i", fetch(track), "-t", str(d), "-af", fade + ",ebur128", "-f", "null", "-").stderr
    gain = LUFS - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    af = f"{fade},volume={gain:.2f}dB,alimiter=limit=0.84:level=false"
    tmp = tempfile.mktemp(suffix=".mp4", dir=os.path.dirname(os.path.abspath(out)))
    try:
        run("ffmpeg", "-y", "-v", "error", "-i", video, "-stream_loop", "-1", "-i", fetch(track), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
            "-af", af, "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", str(d), "-map_metadata", "-1", "-movflags", "+faststart", tmp)
        if problem(tmp):
            raise SystemExit(f"{out}: {problem(tmp)}")
        os.replace(tmp, out)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["tracks"]:
        print("\n".join(f"{k}: {t} ({c})" for k, (t, c) in TRACKS.items()))
    elif a[:1] == ["add"] and len(a) == 4 and a[2] in TRACKS:
        add(*a[1:]); print("wrote", a[3], max_volume(a[3]), "dB max")
    elif a[:1] == ["check"] and len(a) > 1:
        bad = [(f, p) for f in a[1:] if (p := problem(f))]
        for f, p in bad:
            print(f"FAIL {f}: {p}")
        print(f"{len(a) - 1 - len(bad)} of {len(a) - 1} have sound")
        sys.exit(bool(bad))
    else:
        raise SystemExit(__doc__)
