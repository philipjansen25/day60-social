"""Dec 23: Philip approved a founder story, LI-sdr, for Fri Jan 8, 8:37 AM (via HQ). HQ put its text into LI-lastcall-phil's
Buffer post, so LI-lastcall-phil goes back to an unscheduled draft with its text kept."""
import notes
from batch_dec6 import LI_N

W, BID = "2027-w01", "6b1ee72f576400542894b6a4"
SDR = f"{W}-LI-sdr"
NOTES_D23 = {SDR: LI_N + ["Founder story. Facts from founder.ts (Outreach), confirmed by Philip (Dec 23, via HQ).",
                          "Approved by Philip with HQ's plainer opening (Dec 23, via HQ).",
                          f"In Buffer: scheduled by HQ, post {BID} (it replaced LI-lastcall-phil's text in the same post).",
                          "Day60 tagged in Buffer (HQ, Dec 23). Outreach runs as plain text: its page ID is pending.",
                          "Measured on /try visitors 7 days after it posts."]}
PERSON = "2027-w03-LI-personfirst"
NOTES_D23[PERSON] = LI_N + ["Founder story. Facts: Philip, Dec 23, via HQ (playbook §1).",
                            "Approved by Philip for Fri Jan 22, 12:43 PM CT, text exactly as drafted (Dec 23, via HQ).",
                            "Not in Buffer yet: HQ loads it when a LinkedIn slot frees.",
                            "Day60 tagged. Outreach and LivePerson run as plain text: no page IDs yet."]
LATER = set(NOTES_D23)


def specs(entry, one):
    notes.NOTES.update(NOTES_D23)
    e = entry(W, "LI-sdr", channel="linkedin", date="2027-01-08", time="08:37", title="My old job, for an hour",
              format="text", status="approved", postedVia="buffer")
    e["utm_content"] = "li-0108-sdr"
    f = entry("2027-w03", "LI-personfirst", channel="linkedin", date="2027-01-22", time="12:43", title="Pick the person first",
              format="text", status="approved")
    f["utm_content"] = "li-0122-person"
    return [e, f]


def record(SPECS):
    by = {x["id"]: x for x in SPECS}
    by["2027-w02-LI-45min"]["notes"] += ("\nUNSCHEDULED Dec 23: LI-personfirst took Fri Jan 22 (HQ). Jan 22 is only its old date; "
                                         "the Post Library has its current one.")
    e = by[f"{W}-LI-lastcall-phil"]
    e["status"], e["postedVia"] = "draft", ""
    e["notes"] += (f"\nUNSCHEDULED Dec 23: LI-sdr took its slot and its Buffer post ({BID}) (Philip, via HQ). "
                   "Text kept. Jan 8 is only its old date; it needs a new one before it loads.")
