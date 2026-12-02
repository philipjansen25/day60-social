"""Then vs now (HQ, Tue Dec 1, from a viral post Philip sent as an example; format reference in playbook §3).

HQ (second message, Dec 1): bring all three forward. Each takes the slot of the post with the least specific hook in HQ's window
(Facebook and Instagram Dec 3 to 9, LinkedIn Day60 days Dec 8 to 18), and that post moves to the first open slot. Text from the
"Then vs now" sections of 2026-11/wk49, 2026-12/wk50 and 2026-12/wk51 posts.md byte for byte; the card from
2027-01/wk01/build_thennow.py. gen.py calls specs(entry, one), then apply(SPECS) after the other batches."""
import notes

CARD = "2027-01/wk01/p05_thennow_cobalt.png"
DRAFT = ("Drafted for HQ (Social, Dec 1), which asked for it in the next open slot. It goes to HQ in a SCHEDULE message: "
         "Social never writes to Buffer (HQ, Nov 27).")
FORMAT = ('Format: three short "then vs now" lists, the turn in the last block (playbook §3, Dec 1). Our own lines; no years, '
          'no invented or joke numbers, never "stop applying".')
NOTES_TN = {
    "2026-w49-FB-thennow": ["Publishes through Buffer, automatically, as the Day60 Facebook Page.",
                            "The image goes up with its alt text.", "The link stays in the text, as written.",
                            DRAFT, FORMAT, "Takes FB-stronger's slot, Sat Dec 5 (HQ, Dec 1). Before Dec 15: no price, utm_campaign = the post id."],
    "2026-w50-IG-thennow": ["Publishes through Buffer, automatically, on Instagram at 1080x1350 (no expand step).",
                            "The image goes up with its alt text.", "No link in the caption; the bio link stays as it is.",
                            DRAFT, FORMAT, "Takes IG-stronger's slot, Sun Dec 6 (HQ, Dec 1). Before Dec 15: no price."],
    "2026-w51-LI-thennow": ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a text post.",
                            "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).",
                            'Tag Day60: the first "Day60" in the text, page 144030699 (Philip, Nov 26; linkedin-company-ids.md).',
                            "Inside 8 AM to 12:59 PM CT (Philip, Nov 24). Day60 lane: Tue and Fri (Philip, Nov 27).",
                            DRAFT, FORMAT, "Takes LI-firstline's slot, Tue Dec 15 (HQ, Dec 1). HQ added the push window's two Dec 15 lines in Buffer; the link carries utm_campaign=3aday."],
}


def specs(entry, one):
    notes.NOTES.update(NOTES_TN)
    return [
        entry("2026-w49", "FB-thennow", channel="facebook", date="2026-12-05", time="21:21", status="draft",
              title="Job hunting, then and now", format="image", files=one("2026-w49", "FB-thennow", CARD)),
        entry("2026-w50", "IG-thennow", channel="instagram", date="2026-12-06", time="21:04", status="draft",
              title="Job hunting, then and now", format="image", files=one("2026-w50", "IG-thennow", CARD)),
        entry("2026-w51", "LI-thennow", channel="linkedin", date="2026-12-15", time="08:37", status="draft",
              title="Job hunting, then and now", format="text"),
    ]


BUFFER = {"2026-w49-FB-thennow": "6b0f2aebd8d608a754f1ee43", "2026-w50-IG-thennow": "6b0f2aefafe7d4ff7a894fb9",
          "2026-w51-LI-thennow": "6b0f2b5383a0f5cd3ee0951d"}

# HQ, Dec 1: the three bumped posts move to the first open slot on their channel.
MOVES = {
    "2026-w49-FB-stronger": ("2027-01-07", "21:21", "FB-thennow takes Sat Dec 5; Buffer post 6b0cb257f3fb620256777bb5 moved to Thu Jan 7, 9:21 PM CT (HQ, Dec 1)."),
    "2026-w49-IG-stronger": ("2027-01-09", "21:04", "IG-thennow takes Sun Dec 6; Buffer post 6b0cb25e3e3c740122f68747 moved to Sat Jan 9, 9:04 PM CT (HQ, Dec 1)."),
    "2026-w51-LI-firstline": ("2027-02-05", "12:54", "LI-thennow takes Tue Dec 15; LI-firstline took Fri Jan 29, then Fri Feb 5 once the launch "
                              "lanes moved a week (HQ, Dec 2). After the launch, so the dated line and the price line came out and "
                              "the link went back to the post id. Not in Buffer."),
}


def apply(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i in NOTES_TN:  # HQ, Dec 1 (second message): "Good drafts. One change: bring all three forward."
        by[i]["status"] = "approved"
        by[i]["notes"] += "\nApproved by HQ (Dec 1) with the move to this slot."
        by[i]["postedVia"] = "buffer"
        by[i]["notes"] += f"\nIn Buffer: scheduled by HQ Dec 1, post {BUFFER[i]}."
    for i, (d, t, why) in MOVES.items():
        by[i].update(date=d, time=t)
        by[i]["notes"] += f"\nMoved Dec 1 (HQ): {why}"
