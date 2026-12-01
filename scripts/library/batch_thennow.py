"""Then vs now (HQ, Tue Dec 1, from a viral post Philip sent as an example; format reference in playbook §3).

Drafts for HQ, which asked for them in the next open slot on each channel. Text from 2027-01/wk01 and wk04 posts.md
byte for byte (entry() reads it); the card from 2027-01/wk01/build_thennow.py. gen.py calls specs(entry, one)."""
import notes

CARD = "2027-01/wk01/p05_thennow_pink.png"
DRAFT = ("Drafted for HQ (Social, Dec 1), which asked for it in the next open slot. It goes to HQ in a SCHEDULE message: "
         "Social never writes to Buffer (HQ, Nov 27).")
FORMAT = ('Format: three short "then vs now" lists, the turn in the last block (playbook §3, Dec 1). Our own lines; no years, '
          'no invented or joke numbers, never "stop applying".')
NOTES_TN = {
    "2027-w01-FB-thennow": ["Publishes through Buffer, automatically, as the Day60 Facebook Page.",
                            "The image goes up with its alt text.", "The link stays in the text, as written.",
                            DRAFT, FORMAT, "Facebook's first open day: Thu Jan 7. After Jan 5, so the caption carries the line and utm_campaign=3aday."],
    "2027-w01-IG-thennow": ["Publishes through Buffer, automatically, on Instagram at 1080x1350 (no expand step).",
                            "The image goes up with its alt text.", "No link in the caption; the bio link stays as it is.",
                            DRAFT, FORMAT, "Instagram's first open day: Sat Jan 9. After Jan 5, so the caption carries the line."],
    "2027-w04-LI-thennow": ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a text post.",
                            "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).",
                            'Tag Day60: the first "Day60" in the text, page 144030699 (Philip, Nov 26; linkedin-company-ids.md).',
                            "Inside 8 AM to 12:59 PM CT (Philip, Nov 24). Day60 lane: Tue and Fri (Philip, Nov 27).",
                            DRAFT, FORMAT, "Every Day60 day is taken through Jan 26, so it takes Fri Jan 29, the bench's first slot; "
                            "the bench moved back one slot (batch_w49lanes.py)."],
}


def specs(entry, one):
    notes.NOTES.update(NOTES_TN)
    return [
        entry("2027-w01", "FB-thennow", channel="facebook", date="2027-01-07", time="10:41", status="draft",
              title="Job hunting, then and now", format="image", files=one("2027-w01", "FB-thennow", CARD)),
        entry("2027-w01", "IG-thennow", channel="instagram", date="2027-01-09", time="22:18", status="draft",
              title="Job hunting, then and now", format="image", files=one("2027-w01", "IG-thennow", CARD)),
        entry("2027-w04", "LI-thennow", channel="linkedin", date="2027-01-29", time="12:54", status="draft",
              title="Job hunting, then and now", format="text"),
    ]
