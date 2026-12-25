"""Phil's yes to two fixes (Dec 25, via HQ): "4 people who decide" became "closest to the hire" / "close to every hire". HQ saved both in Buffer."""
W1 = "2027-01/wk01/"


def record(SPECS):
    by = {x["id"]: x for x in SPECS}
    r = by["2027-w01-IG-howreel"]
    r["files"] = [
        {"path": W1 + "p10_how_it_works_reel_v2.mp4", "alt": r["files"][0]["alt"]},
        {"path": W1 + "p10_how_it_works_cover_cream_v2.png", "alt": "Paste a job link. Meet the 4 people closest to the hire. Tick the stopwatch: here's one job, start to finish."}]
    r["notes"] += "\nNew opening scene and caption (Phil's yes, Dec 25, via HQ): `build_how_reel_v2.py`. The other scenes are the same as the first run's. Same Buffer post."
    by["2027-w01-LI-varemail"]["notes"] += "\nSecond paragraph reworded (Phil's yes, Dec 25, via HQ): \"Four people are close to every hire.\" Same Buffer post."
