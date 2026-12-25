"""What HQ loaded on Dec 24 (late evening CT), and what waits for Phil's own yes."""
BUFFER = {
    "2027-w08-LI-process-nextjob": "6b2df63f3b7750b7ea69483f", "2026-w52-LI-scoreboard": "6b2df6411190b2fe8472b872",
    "2027-w03-LI-process-employed": "6b2df64320526577bb3390d1", "2026-w52-LI-filters": "6b2df6442b0a871074acda8e",
    "2026-w52-LI-fourdrafts": "6b2df6462b0a871074acdac5", "2026-w52-LI-translate": "6b2df6493b7750b7ea694902",
    "2027-w01-LIP-noreply": "6b2df6511190b2fe8472bef4", "2027-w01-LIP-notyet": "6b2df6546a8dfd2bf7a1b850",
    "2027-w01-LIP-switch": "6b2df6579150bd720a1b3308", "2027-w01-LIP-askonce": "6b2df65a20526577bb339609",
    "2027-w01-LIP-finalround": "6b2df65db153ef714d06014b", "2027-w01-LIP-noshow": "6b2df6603b7750b7ea694bdc",
}
WAIT = """2026-w53-LI-stopdate 2026-w53-LI-fouremails 2026-w52-LI-threejobs 2026-w50-LI-ats 2027-w01-LI-daybefore
2026-w51-LI-firstline 2027-w01-LI-varemail 2026-w51-LI-stages 2027-w01-LIP-ghosted 2027-w01-LIP-firsthour
2026-w53-IG-newyear 2026-w53-IG-five 2026-w53-IG-readline 2027-w01-IG-instead 2027-w03-IG-newname 2026-w51-IG-bullet
2027-w01-IG-howreel 2026-w51-IG-podclear 2027-w04-IG-process-google 2026-w46-IG5-r2 2027-w02-IG-entrylevel
2027-w02-IG-yourself 2026-w47-IG-resume-r2 2027-w03-IG-oneask 2027-w03-IG-outloud 2027-w10-IG-process-onepage
2026-w47-IG-firstjob-r2 2027-w03-IG-nonumbers 2027-w03-IG-resumereel 2027-w04-IG-piles 2026-w47-IG-onejob-r2
2026-w47-IG-redpen-r2""".split()
FC = "2027-w03-LI-process-employed"
FC_LINK = "https://getday60.com/try?utm_source=linkedin&utm_medium=social&utm_campaign=2027-w03-LI-process-employed"


def record(SPECS):
    by = {x["id"]: x for x in SPECS}
    for i, b in BUFFER.items():
        by[i]["postedVia"] = "buffer"
        by[i]["notes"] += f"\nIn Buffer: scheduled by HQ (Dec 24), post {b}."
    by[FC]["firstComment"] = "Day60 is free to try:\n" + FC_LINK
    by[FC]["notes"] += "\nLink test (HQ, Dec 24): the link is in the first comment, which Buffer posts."
    for i in WAIT:
        by[i]["status"] = "draft"
        by[i]["notes"] += "\nWaiting for Phil's own yes (HQ, Dec 24). Not approved until HQ passes it on; earlier approvals in these notes don't count."
