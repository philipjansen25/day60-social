"""HQ moved two Page posts in Buffer (Phil's change of plan). HQ holds the new dates; this repo doesn't."""


def record(SPECS):
    by = {x["id"]: x for x in SPECS}
    for i in ("2027-w01-LIP-notyet", "2027-w01-LIP-switch"):
        by[i]["date"] = ""
        by[i]["notes"] = "UNDATED (HQ, Dec 25): moved earlier in Buffer; HQ holds the date. The link tag keeps its old slug.\n" + by[i]["notes"]
