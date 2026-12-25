"""HQ, Dec 25: two LinkedIn posts link to the tool they talk about, three Instagram posts say where the resume
builder is, and the notes stop saying Buffer can't post a first comment."""
OLD = "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19)."
LI = {"2026-w51-LI-resume": "resume-builder", "2026-w53-LI-subject": "message-checker"}
IG = ("2026-w51-IG-bullet", "2026-w49-IG-stronger", "2026-w53-IG-readline")


def record(SPECS):
    for r in SPECS:
        if r.get("notes"):
            r["notes"] = r["notes"].replace(OLD, "No first comment.")
        if r["id"] in LI:
            r["link"] = (r.get("link") or "").replace("getday60.com/try?", f"getday60.com/{LI[r['id']]}?")
            r["notes"] += f"\nLinks to /{LI[r['id']]}, not /try (HQ, Dec 25). Not in Buffer yet."
        if r["id"] in IG:
            r["notes"] += "\nCaption line changed (HQ, Dec 25): the link in bio opens the job preview, so it now says \"choose Free tools\"."
        if r["id"] in IG:
            r["notes"] += " HQ saved it in Buffer."
        if r["id"] == "2026-w49-IG-stronger":
            r["notes"] += "\nThe email step is in the caption now (HQ, Dec 25)."
