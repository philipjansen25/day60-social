"""Format test (HQ, Dec 24: yes to all five, as a test): two tiles become carousels, two Reels run again, IG-newname moves,
two Facebook posts run without a card, and three Facebook posts move to empty days."""
import notes
from batch_w51 import FB_N, IG_N

TEST = "Format test (HQ, Dec 24). "
REEL = ["Publishes through Buffer, automatically, on Instagram as a Reel (1080x1920).", IG_N[2]]
W1 = "2027-01/wk01/"
HOW, RES = "2027-w01-IG-howreel", "2027-w03-IG-resumereel"
NOTES_24B = {
    HOW: REEL + ["The video's first frame is the cover: thumbnailOffset 500.",
                 "Runs again: 2026-w46-IG2 went out Nov 9, exactly 60 days earlier. Same file; the caption's last line is now \"Free to try, link in bio.\"",
                 TEST + "Social checked every scene against today's rules; approved by HQ (Dec 24), \"Meet\" kept. Silent."],
    RES: REEL + ["The video's first second is the cover (cover-first video): thumbnailOffset 500.",
                 "Runs again: 2026-w48-IG-rb-reel-r2 went out Nov 24, exactly 60 days earlier. Rendered again: resume has no accent; pink cover.",
                 "\"Day60 itself is free to try.\" added to the caption, as in IG-resume-r2.",
                 TEST + "Approved by HQ, new file and caption line included (Dec 24)."],
}
# Three approved evergreen Facebook posts fill the days the moves left empty (HQ, Dec 24).
FILLS = [('2027-w03', 'FB-whattosay', '2027-01-23', '21:09', 'What to say to someone looking', []),
         ('2027-w04', 'FB-notaquestion', '2027-01-24', '09:52', 'Ask something they can answer', [{'path': 'evergreen/not_a_question_cobalt.png', 'alt': "Thoughts? isn't a question. It's homework. Illustrative example: is the backlog people or process?"}]),
         ('2027-w04', 'FB-overqualified', '2027-01-25', '20:42', 'Answer overqualified before they ask', [{'path': 'evergreen/overqualified_pink.png', 'alt': 'Overqualified: answer it before they wonder. Say why this job in your first note.'}])]
for w, p, d, t, ti, fs in FILLS:
    NOTES_24B[f"{w}-{p}"] = [l for l in FB_N if fs or not l.startswith("The image")] + ["Fills an empty day. Text approved by HQ (Dec 24); only the link's tag changed."]
LATER = set(NOTES_24B)


def specs(entry, one):
    notes.NOTES.update(NOTES_24B)
    return [
        entry("2027-w01", "IG-howreel", channel="instagram", date="2027-01-08", time="22:04", status="approved",
              title="How it works Reel", format="video",
              files=[{"path": "2026-11/wk46/p13_how_it_works_reel.mp4",
                      "alt": "Reel: paste a job link, Day60 finds the 4 people, Tick checks the message, you send it. Invented example."},
                     {"path": W1 + "p10_how_it_works_cover_cream.png", "alt": "Paste a job link. Meet the 4 people who decide. Tick the stopwatch: here's one job, start to finish."}]),
        entry("2027-w03", "IG-resumereel", channel="instagram", date="2027-01-23", time="22:53", status="approved",
              title="The resume builder, as a Reel", format="video",
              files=[{"path": "2026-11/wk48/p03_resume_reel_v5_cover.mp4", "alt": ""},
                     {"path": "2027-01/wk04/p03_resume_cover_pink_grid.png",
                      "alt": "Tailor your resume to one job, with no account: the free resume builder in 4 steps. getday60.com/resume-builder"}]),
    ] + [entry(w, p, channel="facebook", date=d, time=t, title=ti, format="image" if fs else "text", status="approved", files=fs)
         for w, p, d, t, ti, fs in FILLS]


CAROUSELS = {
    "2026-w53-IG-five": [("2026-12/wk53/p06_one_job_lime.png", None),
        (W1 + "p08_one_job_2.png", "Step 1: write down five jobs you'd actually take. A blank list, numbered 1 to 5."),
        (W1 + "p08_one_job_3.png", "Step 2: pick the one you want most. One line on the list is marked."),
        (W1 + "p08_one_job_4.png", "Step 3: find the person that role reports to. Example posting: Account Executive, reports to Head of Sales."),
        (W1 + "p08_one_job_5.png", "Step 4: send them a short note. One problem their team has, one line of proof, one easy question.")],
    "2027-w01-IG-instead": [(W1 + "p09_six_lines_1.png", "Six lines to swap before your next note. \"I hope this finds you well\" is crossed out."),
        (W1 + "p09_six_lines_2.png", "Be specific. Write a dated fact about them, and offer a time: \"Tue or Wed, 15 minutes?\""),
        (W1 + "p09_six_lines_3.png", "Instead of \"Just following up,\" one new reason to write. Instead of \"I'm passionate about,\" one result with a number."),
        (W1 + "p09_six_lines_4.png", "Instead of \"To whom it may concern,\" their first name. \"Sorry to bother you\": cut it."),
        (W1 + "p09_six_lines_5.png", "All six swaps in one table, to save for your next note.")],
}
MOVES = {"2027-w03-IG-newname": ("2027-01-06", "16:14", "Sat Jan 23"), "2027-w04-FB-piles": ("2027-01-08", "08:12", "Mon Jan 25"),
         "2027-w04-FB-newname": ("2027-01-09", "22:32", "Sun Jan 24"), "2027-w03-FB-nonumbers": ("2027-01-12", "07:02", "Sat Jan 23")}


def record(SPECS):
    by = {e["id"]: e for e in SPECS}
    for i, slides in CAROUSELS.items():
        e = by[i]
        old = e["files"][0]["alt"]
        e["format"] = "carousel"
        e["files"] = [{"path": p, "alt": a or old} for p, a in slides]
        e["notes"] += "\n" + TEST + "Now a 5-slide carousel, slides in the listed order (2027-01/wk01/build_carousels.py); caption unchanged. HQ approved the slides (Dec 24)."
    for i, (d, t, was) in MOVES.items():
        by[i]["date"], by[i]["time"] = d, t
        by[i]["notes"] += f"\nMoved from {was} to an empty day (HQ, Dec 24)."
    for i in ("2026-w53-FB-readline", "2026-w53-FB-question"):
        e = by[i]
        e["format"], e["files"] = "text", []
        e["notes"] = "\n".join(l for l in e["notes"].split("\n") if not l.startswith(("The image goes up", "Reuses an Instagram card", "Card:")))
        e["notes"] += "\n" + TEST + "Runs as text with no card, for this post only. Once live, note whether the link shows its own preview picture."
