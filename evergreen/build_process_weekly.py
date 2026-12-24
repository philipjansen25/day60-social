"""Weekly cards for the "proven process you run yourself" series (Phil, Dec 24: once a week on each channel). Drafts for HQ. No dates here.
One step or one moment a card; the five steps are never listed here.
Run from repo root: python3 evergreen/build_process_weekly.py [names]
"""
import json, os, subprocess, sys
EVG = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, EVG)
import build_cards as ev
from grounds import *  # noqa
ev.b.jobs.clear()
F = ev.F


def c(name, g, sticker, head, size, sub, sub_top, box, box_top, pose, tick_top):
    ev.c("process_" + name, g, sticker, head, size, sub, sub_top, box, box_top, pose, tick_top)


X = f"text-decoration:line-through;text-decoration-color:{CORAL_TEXT};text-decoration-thickness:5px;color:{MUTED_TEXT}"
# Instagram
c("closeit", "pink", "Closing a job", "How to know a job is done.", 124, "Any one of these will do.", 520,
  f"They said no.<br>Day 7 passed, no reply.<br>{F('You don&rsquo;t want it.')}", 660, "waving", 650)
c("keepnotes", "coral", "Before you move on", "Four things to keep from every job.", 112, "The next job starts here.", 520,
  f"Who answered<br>What you asked<br>What they said<br>{F('What you&rsquo;d change')}", 660, "pointing", 650)
c("day2", "coral", "Day 2", "A follow-up needs something new.", 112, "Pick one.", 520,
  f'<span style="{X}">&ldquo;Just checking in&rdquo;</span><br>A thing you read<br>A thing you finished<br>{F("A better question")}', 640, "running", 660)
c("board", "pink", "An invented example", "Three jobs.<br>Three next steps.", 116, "One line each.<br>That&rsquo;s the whole board.", 520,
  f"Job A: write the notes<br>Job B: follow up Tuesday<br>{F('Job C: prepare')}", 700, "celebrating", 660)
c("changeone", "mint", "After a slow week", "Change<br>one thing.", 150, "Not all four.", 560,
  f"{F('The first line')}<br>The person<br>The proof<br>The question", 690, "pointing", 660)
c("missing", "ink", "The 4 people", "Only found three of the four?", 124, "A blank isn&rsquo;t a reason to wait.", 520,
  f"Write to the three.<br>Then ask one of them:<br>{F('who&rsquo;s the fourth?')}", 720, "waving", 650)
# Facebook
c("dayafter", "mint", "At home", "The day<br>after a no.", 150, "Coffee first.<br>Then the next step.", 560,
  f"&ldquo;Want to show me<br>{F('the next one?')}&rdquo;", 760, "waving", 650)
c("place", "coral", "At home", "Give the job search a chair.", 132, "When you leave the chair,<br>you&rsquo;re off.", 530,
  f"One chair<br>One notebook<br>{F('One job at a time')}", 720, "waving", 650)
c("secondreader", "cobalt", "Two questions", "Be someone&rsquo;s second reader.", 120, "Read their note<br>before it goes out.", 520,
  f"Is it about them?<br>{F('Can they answer it?')}", 720, "pointing", 640)
c("restart", "lime", "Life happens", "Missed a week?<br>Pick up where<br>you stopped.", 108, "Nothing starts over.", 620,
  f"Find the last thing you did.<br>{F('Do the next one.')}", 750, "running", 700)
c("keepname", "pink", "Worth writing down", "The job said no. Keep the person.", 120, "Someone took the time<br>to answer.", 520,
  f"Name<br>What they told you<br>{F('When to write again')}", 720, "celebrating", 650)
c("celebrate", "mint", "Small wins count", "Celebrate the step, not just the offer.", 116, "The offer isn&rsquo;t up to them.<br>The step is.", 540,
  f"&ldquo;You sent it?<br>{F('Good. Dinner&rsquo;s on me.')}&rdquo;", 730, "celebrating", 650)

if __name__ == "__main__":
    only = sys.argv[1:]
    jobs = [j for j in ev.b.jobs if not only or any(o in j["png"] for o in only)]
    jf = os.path.join(ev.b.TMP, "w.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ev.ROOT, "templates", "render_many.js"), jf], check=True)
