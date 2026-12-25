"""Buffer is on the paid plan (HQ, Dec 24): two LinkedIn posts HQ loaded that night."""
BUFFER = {"2027-w01-LI-newlist": "6b2c0db028a704705db9da8d", "2027-w03-LI-personfirst": "6b2df2f59150bd720a1a620a"}


def record(SPECS):
    by = {x["id"]: x for x in SPECS}
    p = by["2027-w03-LI-personfirst"]
    p["notes"] = p["notes"].replace("\nNot in Buffer yet: HQ loads it when a LinkedIn slot frees.", "")
    for i, b in BUFFER.items():
        by[i]["postedVia"] = "buffer"
        if b not in by[i]["notes"]:
            by[i]["notes"] += f"\nIn Buffer: scheduled by HQ (Dec 24), post {b}."
