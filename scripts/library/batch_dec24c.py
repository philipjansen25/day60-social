"""First three posts of the "proven process you run yourself" series (approved by Philip, Dec 24, via HQ), and what they replace.
Every post in the series has "-process" in its id, so its numbers can be pulled together."""
import notes
from batch_w51 import FB_N, IG_N, LI_N

OK = "Approved by Philip (Dec 24, via HQ). Series: a proven process you run yourself (playbook \u00a73)."
P = "2027-01/wk02/p12_process_"
NOTES_24C = {
    "2027-w03-LI-process": LI_N + [OK, "HQ loads it as a LinkedIn slot frees."],
    "2027-w02-IG-process": IG_N + [OK, "Buffer ID: 6b2d7a857d6a8c0c228f8c3a (HQ, Dec 24; read back by Social). Don't load again."],
    "2027-w02-FB-process": [l for l in FB_N if not l.startswith("The image")] + [OK, "Text only.", "Buffer ID: 6b2d7a7861e424a9f8b5f65f (HQ, Dec 24; read back by Social). Don't load again."],
}
LATER = set(NOTES_24C)
ALTS = ["Your job search: five steps you can run again. Once for this job. Again for the next one.",
        "Step 1: pick a job you'd take, note one problem that team has. Step 2: find the 4 people closest to the hire.",
        "Step 3: write each one a short note. Step 4: follow up with something new on day 2 and day 7. Then stop.",
        "Step 5: prepare. Bring what their team is working on, a result you can explain, a question about the work.",
        "Next job? Back to step 1. The five steps in one list. A good coach helps. The process is still yours."]


def specs(entry):
    notes.NOTES.update(NOTES_24C)
    return [
        entry("2027-w02", "IG-process", channel="instagram", date="2027-01-10", time="12:14", status="approved", title="Five steps you can run again",
              format="carousel", files=[{"path": f"{P}{i}.png", "alt": a} for i, a in enumerate(ALTS, 1)]),
        entry("2027-w02", "FB-process", channel="facebook", date="2027-01-12", time="07:02", status="approved", title="Five lines for the fridge",
              format="text", files=[]),
        entry("2027-w03", "LI-process", channel="linkedin", date="2027-01-19", time="09:39", status="approved", title="The process should be yours",
              format="text", files=[]),
    ]


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for old, new in (("2026-w51-IG-wordfile", "IG-process"), ("2027-w03-FB-nonumbers", "FB-process")):
        by[old]["status"] = "replaced"
        by[old]["notes"] += f"\nReplaced by {new} (Philip, Dec 24, via HQ)."
    by["2026-w51-LI-stages"].update(date="2027-01-21", time="08:07")
    by["2026-w51-LI-stages"]["notes"] = "Day60 fill (H lane empty)\n" + by["2026-w51-LI-stages"]["notes"] + "\nMoved from Jan 19 to Thu Jan 21, 8:07 AM CT: LI-process takes Jan 19 (HQ, Dec 24)."
    n = by["2026-w52-LI-nopremium"]
    n["date"] = ""
    n["notes"] = "UNDATED (HQ, Dec 24): LI-stages takes Jan 21. Still approved; Social sends HQ the new slot.\n" + n["notes"]
    # HQ, Dec 24: four benched LinkedIn posts get new dates (HQ holds them) and the free line; three drafts are dropped.
    for i, what in (("2026-w50-LI-findhm", ""), ("2026-w52-LI-plainnote", ' "Sales development taught me" is now "Sales taught me".'),
                    ("2026-w53-LI-subject", ""), ("2026-w53-LI-nudge", " The holiday-week lines are out.")):
        by[i]["date"] = ""
        by[i]["notes"] = ("UNDATED (HQ, Dec 24): approved; HQ holds the new date.\n" + by[i]["notes"]
                          + '\nText changed (HQ, Dec 24): "Day60 is free to try." added above the link.' + what)
    for i, why in (("2026-w49-LI-target", "LI-deel already told this story"), ("2026-w50-LI-checker", "never confirmed by Philip"),
                   ("2026-w51-LI-fourpeople", "never confirmed by Philip")):
        by[i]["status"] = "replaced"
        by[i]["notes"] += f"\nDropped (HQ, Dec 24): {why}."
