"""Facebook stopped (Phil, Dec 24, via HQ): every unposted Facebook row is retired. Text and pictures stay."""
LAST_POSTED = "2026-12-24"  # the last Facebook post that went out before the stop
NOTE = "Retired: Facebook stopped (Phil, Dec 24, via HQ)."


def record(SPECS):
    n = 0
    for p in SPECS:
        if p["channel"] != "facebook" or p["status"] not in ("draft", "approved"):
            continue
        if p["date"] and p["date"] <= LAST_POSTED:
            continue
        p["status"] = "retired"
        p["notes"] = (p["notes"].rstrip() + "\n" + NOTE).lstrip()
        n += 1
    return n
