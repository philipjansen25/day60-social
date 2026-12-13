"""Drafts for HQ from the Wed Dec 2 top-up (Social): two H posts and two pipeline posts for Dec 14 to 20, the MoltSets
post (HQ, Dec 2: Philip's yes), LinkedIn's last call before the paid launch (Mon Jan 11), and the first job-seeker
"Instead of / Write" card for Instagram and Facebook. Text from the Dec 2 sections of 2026-12/wk51, 2026-12/wk52 and
2027-01/wk01 posts.md byte for byte; the card from 2027-01/wk01/build_insteadof.py."""
import notes

LI_N = ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a text post.",
        "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).", "Inside 8 AM to 12:59 PM CT (Philip, Nov 24).",
        "Company tags: every company the post names, on its first mention, written as the page's exact name (Philip and HQ, Dec 2; linkedin-company-ids.md)."]
IG_N = ["Publishes through Buffer, automatically, on Instagram at 1080x1350 (no expand step).",
        "The image goes up with its alt text.", "No link in the caption; the bio link stays as it is."]
FB_N = ["Publishes through Buffer, automatically, as the Day60 Facebook Page.",
        "The image goes up with its alt text.", "The link stays in the text, as written."]
DRAFT = "Drafted by Social (Wed Dec 2 top-up). Approved by HQ (Dec 2); LI-H-samescreen with HQ's quote fix (single quotes inside)."
DATED = ("Names the launch date, Mon Jan 11, which HQ confirmed (Dec 2, Philip's pick): it goes into Buffer in a normal top-up as the cap allows. "
         "The two dated lines are HQ's, word for word; utm_campaign=3aday, utm_content = the post id.")
H_N = ["H day. Entirely professional, H's own words and facts, from H's newsroom. Hashtags above the link; the article link ends the post (HQ, Nov 27)."]
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4)."]
INSTEAD = 'instead-of (HQ, Dec 2: the "Instead of / Write" format; HQ compares its saves and shares in the weekly review).'
CARD = "2027-01/wk01/p06_insteadof_cobalt.png"
NOTES_D2 = {
    "2026-w51-LI-H-showcase": LI_N + H_N + [DRAFT, "Source: hcompany.ai newsroom, \"Introducing the H Showcase\" (Dec 1), read Dec 2; the newest article not yet posted."],
    "2026-w51-LI-instead": LI_N + P_N + [DRAFT, INSTEAD, "The pipeline version: weak and strong prospecting lines of our own, in Phil's sales voice."],
    "2026-w51-LI-H-samescreen": LI_N + H_N + [DRAFT, "Source: hcompany.ai newsroom, \"Same screen, two approaches\" (Nov 10), read Dec 2; the next newest article not yet posted."],
    "2026-w52-LI-length": LI_N + P_N + [DRAFT, "research (HQ, Dec 2): seed #2, Smartlead 2026, 850M+ emails; figures checked on the page Dec 2. At most one stat post a week per channel.", "Edited Dec 13 (Social): all five length bands, as the source lists them (rechecked Dec 13); HQ approved the edit (Dec 13): Wednesday's top-up schedules it with all five bands."],
    "2027-w01-IG-instead": IG_N + [DRAFT, INSTEAD, DATED, "Grid: Jan 1 pink, Jan 2 lime, Jan 3 mint, Jan 4 cobalt."],
    "2027-w01-FB-instead": FB_N + [DRAFT, INSTEAD, DATED],
    "2027-w01-LI-moltsets": LI_N + [DRAFT, "MoltSets post (HQ, Dec 2: Philip's yes): the first open Day60 slot from Dec 15. No promise of an email for every person; no numbers about MoltSets.", DATED],
    "2027-w01-LI-lastcall": LI_N + [DRAFT, "LinkedIn's last call before the paid launch (HQ, Dec 2: Sunday is a pipeline day, so LinkedIn's is Fri Jan 8). \"Before Monday\" means Jan 11.", DATED],
}
LATER = set(NOTES_D2)  # gen.py keeps these out of the Nov 27 one-pass approval


def specs(entry, one):
    notes.NOTES.update(NOTES_D2)
    out = []
    for w, pid, date, time, title, topic in [
        ("2026-w51", "LI-H-showcase", "2026-12-14", "11:43", "The H Showcase", "h"),
        ("2026-w51", "LI-instead", "2026-12-16", "10:46", "Six cold email lines to swap", "pipeline"),
        ("2026-w51", "LI-H-samescreen", "2026-12-17", "11:58", "Same screen, two approaches", "h"),
        ("2026-w52", "LI-length", "2026-12-20", "09:13", "Shorter first emails", "pipeline"),
        ("2027-w01", "LI-moltsets", "2027-01-05", "10:38", "A job search isn't a sequence", "day60"),
        ("2027-w01", "LI-lastcall", "2027-01-08", "11:27", "Free sprints end January 11", "day60"),
    ]:
        e = entry(w, pid, channel="linkedin", date=date, time=time, title=title, format="text", status="approved")
        e["topic"] = topic
        out.append(e)
    out += [
        entry("2027-w01", "IG-instead", channel="instagram", date="2027-01-04", time="18:47", status="approved",
              title="Six lines to swap", format="image", files=one("2027-w01", "IG-instead", CARD)),
        entry("2027-w01", "FB-instead", channel="facebook", date="2027-01-05", time="07:52", status="approved",
              title="Six lines to swap", format="image", files=one("2027-w01", "FB-instead", CARD)),
    ]
    return out
