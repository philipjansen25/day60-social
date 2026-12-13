"""LinkedIn company tags (Philip via HQ, Wed Dec 2, 2026: "I want linkedin posts tagging all companies mentioned in the post").

Reads the table in linkedin-company-ids.md and gives every LinkedIn post that isn't posted an `annotations` list:
one entry per listed company it names, on the first match of one of the company's Match texts, as Buffer needs it.
Rows whose Page ID is "pending" are skipped here; check-library.mjs warns about them."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def companies():
    rows, on = [], False
    for line in open(os.path.join(ROOT, "linkedin-company-ids.md")):
        if line.startswith("| Company | Match |"):
            on = True
            continue
        if not on:
            continue
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set(cells[0]) <= set("-"):
            continue
        name, match, pid, vanity, local = cells[:5]
        rows.append({"company": name, "match": [m.strip() for m in match.split(" / ")], "id": pid,
                     "vanityName": vanity, "localizedName": local})
    return rows


def pattern(m):
    return re.compile(r"(?<![A-Za-z0-9@#/._-])" + re.escape(m) + r"(?![A-Za-z0-9])")


def first_mention(text, row):
    hits = [(mo.start(), mo.group(0)) for m in row["match"] for mo in [pattern(m).search(text)] if mo]
    return min(hits) if hits else None


def annotate(entries):
    """HQ, Dec 2: Buffer accepts a tag only when the tagged text is the page's exact name (localizedName), so the tag
    goes on the first occurrence of the localizedName; check-library.mjs makes sure that's also the first mention."""
    rows = [r for r in companies() if r["id"] != "pending"]
    for e in entries:
        if e["channel"] != "linkedin" or e["status"] in ("posted", "replaced"):
            continue
        if "Philip's own post" in e.get("notes", "") or "Edited by Philip in Buffer" in e.get("notes", ""):
            e["annotations"] = []  # HQ, Dec 13: no tags added to posts Philip scheduled or edited himself; Buffer holds his version
            continue
        anns = []
        for r in rows:
            mo = pattern(r["localizedName"]).search(e["text"])
            if mo:
                anns.append({"id": r["id"], "entity": f"urn:li:organization:{r['id']}", "vanityName": r["vanityName"],
                             "localizedName": r["localizedName"], "link": f"https://www.linkedin.com/company/{r['id']}",
                             "start": mo.start(), "length": len(r["localizedName"])})
        anns.sort(key=lambda a: a["start"])
        e["annotations"] = anns
