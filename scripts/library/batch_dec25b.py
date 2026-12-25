"""Phil said yes to all 32 waiting posts (Dec 25, via HQ) and HQ loaded them. The page moved to 3 posts a week, and HQ holds its dates."""
BUFFER = {
    "2026-w53-LI-stopdate": "6b2dfa1bb153ef714d07189e",
    "2026-w53-LI-fouremails": "6b2dfa1cb153ef714d0718b6",
    "2026-w52-LI-threejobs": "6b2dfa1c1190b2fe8473d9eb",
    "2026-w50-LI-ats": "6b2dfa1d9150bd720a1c2513",
    "2027-w01-LI-daybefore": "6b2dfa1e9150bd720a1c251d",
    "2026-w51-LI-firstline": "6b2dfa1e1190b2fe8473d9f0",
    "2027-w01-LI-varemail": "6b2dfa1f1190b2fe8473d9f7",
    "2026-w51-LI-stages": "6b2dfa2020526577bb349a7f",
    "2027-w01-LIP-ghosted": "6b2dfa20b153ef714d0718bb",
    "2027-w01-LIP-firsthour": "6b2dfa596a8dfd2bf7a2d6c2",
    "2026-w53-IG-newyear": "6b2dfac51444d0e1aa27d272",
    "2026-w53-IG-five": "6b2dfac53b7750b7ea6a8f3b",
    "2026-w53-IG-readline": "6b2dfac620526577bb34c976",
    "2027-w01-IG-instead": "6b2dfac71444d0e1aa27d289",
    "2027-w03-IG-newname": "6b2dfac73b7750b7ea6a8f3d",
    "2026-w51-IG-bullet": "6b2dfac86a8dfd2bf7a2f30f",
    "2027-w01-IG-howreel": "6b2dfac82b0a871074ae5821",
    "2026-w51-IG-podclear": "6b2dfac91444d0e1aa27d7a7",
    "2027-w04-IG-process-google": "6b2dfaca2b0a871074ae5862",
    "2026-w46-IG5-r2": "6b2dfaca3b7750b7ea6a8f85",
    "2027-w02-IG-entrylevel": "6b2dfacb2b0a871074ae5924",
    "2027-w02-IG-yourself": "6b2dfacc2b0a871074ae5927",
    "2026-w47-IG-resume-r2": "6b2dfb0a6a8dfd2bf7a302d1",
    "2027-w03-IG-oneask": "6b2dfb0a1444d0e1aa27efd3",
    "2027-w03-IG-outloud": "6b2dfb0b6a8dfd2bf7a302f6",
    "2027-w10-IG-process-onepage": "6b2dfb0c2b0a871074ae6964",
    "2026-w47-IG-firstjob-r2": "6b2dfb0cb153ef714d075480",
    "2027-w03-IG-nonumbers": "6b2dfb0e9150bd720a1c63d5",
    "2027-w03-IG-resumereel": "6b2dfb0e6a8dfd2bf7a30580",
    "2027-w04-IG-piles": "6b2dfb0f20526577bb34dd16",
    "2026-w47-IG-onejob-r2": "6b2dfb0d1444d0e1aa27f0e5",
    "2026-w47-IG-redpen-r2": "6b2dfb101190b2fe8474335f",
}
PAGE_MOVED = ["2027-w01-LIP-noreply", "2027-w01-LIP-askonce", "2027-w01-LIP-finalround", "2027-w01-LIP-noshow", "2027-w01-LIP-ghosted"]
_T = "https://getday60.com/try?utm_source=linkedin&utm_medium=social&utm_campaign="
FC = {"2026-w52-LI-threejobs": "&utm_content=li-0111-threejobs", "2026-w51-LI-firstline": "", "2026-w51-LI-stages": ""}  # the link sits in the first comment


def record(SPECS):
    by = {x["id"]: x for x in SPECS}
    for i, b in BUFFER.items():
        p = by[i]
        p["status"], p["postedVia"] = "approved", "buffer"
        p["notes"] = "\n".join(n for n in p["notes"].split("\n") if not n.startswith("Waiting for Phil's own yes"))
        p["notes"] += f"\nAPPROVED by Phil himself (Dec 25, via HQ).\nIn Buffer: scheduled by HQ (Dec 25), post {b}."
    for i, tail in FC.items():
        p = by[i]
        assert "The link is in the first comment." in p["text"], i
        p["firstComment"] = "Day60 is free to try:\n" + _T + i + tail
        p["notes"] += "\nLink test (HQ, Dec 25): the link is in the first comment, which Buffer posts."
    for i in PAGE_MOVED:
        by[i]["date"] = ""
        by[i]["notes"] = "UNDATED (HQ, Dec 25): moved in Buffer for the page's 3 a week; HQ holds the date. The link tag keeps its old slug.\n" + by[i]["notes"]
