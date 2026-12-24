"""Evergreen cards (Social). Instagram 1080x1350; Facebook reuses the same files. No "Link in bio" on any card.

Run from repo root: python3 evergreen/build_cards.py [names to render, default all]
"""
import importlib.util, json, os, subprocess, sys
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(WK)
spec = importlib.util.spec_from_file_location("build_w53", os.path.join(ROOT, "2026-12/wk53/build_w53.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
from grounds import *  # noqa
b.jobs.clear(); b.WK = WK
F, card = b.F, b.card
EX = '<span style="font-size:26px;letter-spacing:.04em">ILLUSTRATIVE EXAMPLE</span><br>'


def sp(g):
    a, c = {"ink": (PINK, MINT), "cobalt": (WHITE, PINK), "lime": (WHITE, PINK)}.get(g, (WHITE, INK))
    return spark(900, 110, 60, a) + spark(990, 220, 34, c)


def c(name, g, sticker, head, size, sub, sub_top, box, box_top, pose, tick_top, sparks=None):
    card(f"{name}_{g}", g, sticker, PINK if g == "ink" else WHITE, head, size, sub, sub_top, box, box_top, pose, tick_top, sparks or sp(g))


c("recruiter_call", "pink", "Recruiter call", "Ask the recruiter one thing.", 116,
  "They&rsquo;ve talked to the hiring manager. You haven&rsquo;t yet.", 500,
  f"&ldquo;What does the hiring manager {F('need most?')}&rdquo;", 740, "pointing", 640)
c("one_list", "coral", "Keep track", "One list. Four columns.", 124,
  "Not twelve tabs and a feeling.", 500,
  f"Job<br>Person<br>Date you wrote<br>{F('Next step')}", 680, "celebrating", 640)
c("has_the_job", "ink", "Someone on the team", "Talk to someone who has the job.", 112,
  "The posting says what they want. They know what it&rsquo;s like.", 510,
  f"&ldquo;What takes up {F('most of your week?')}&rdquo;", 770, "waving", 650)
c("references", "pink", "References", "Tell them before the phone rings.", 112,
  "A surprised reference is a short reference.", 510,
  f"Send the posting and {F('two things to mention.')}", 740, "waving", 640)
c("groundhog", "mint", "Groundhog Day", "Six more weeks of &ldquo;under review.&rdquo;", 112,
  "He saw his shadow. He also saw the portal.", 520,
  f"Don&rsquo;t wait for spring. {F('Write to a person.')}", 780, "waiting", 650)
c("groundhog_early", "mint", "Groundhog Day", "Spring is early.<br>The portal isn&rsquo;t.", 112,
  "No shadow. No reply, either.", 520,
  f"Don&rsquo;t wait for a thaw. {F('Write to a person.')}", 780, "waiting", 650)
c("count_the_is", "lime", "Message craft", "Count the I&rsquo;s.", 140,
  "If every line starts with &ldquo;I,&rdquo; the note is about you.", 440,
  "Turn one of them into a line about their team.", 720, "thinking", 600)
c("the_gap", "mint", "Resume tip", "A gap needs one line.", 124,
  "Not a paragraph. Not an apology.", 500,
  EX + f"&ldquo;I took a year to care for a parent. {F('I&rsquo;m ready now.')}&rdquo;", 660, "waving", 640)
c("urgently_hiring", "cobalt", "Now hiring", "Urgently hiring. (Since spring.)", 116,
  "The posting is old. The need may not be.", 510,
  f"Ask the manager: {F('is this still open?')}", 740, "waiting", 640)
c("after_the_no", "ink", "After a final round", "They said no. Ask one question.", 112,
  "Thank them first. Then keep it easy to answer.", 510,
  f"&ldquo;What would have {F('made it a yes?')}&rdquo;", 740, "thinking", 650)
c("which_part", "coral", "Valentine&rsquo;s Day", "&ldquo;I love your company.&rdquo; Which part?", 104,
  "Love is nice. Specific is better.", 600,
  f"Name one thing {F('they did lately.')}", 780, "celebrating", 640,
  sparks=spark(900, 90, 60, WHITE) + spark(800, 160, 34, INK))
c("holiday_monday", "mint", "Holiday Monday", "Their office is closed. Your draft isn&rsquo;t.", 100,
  "A quiet day is a good day to write.", 560,
  f"Write it today. {F('Send it Tuesday.')}", 760, "running", 640)
c("overqualified", "pink", "&ldquo;Overqualified&rdquo;", "Answer it before they wonder.", 112,
  "They&rsquo;re asking one thing: will you stay?", 510,
  f"Say {F('why this job')} in your first note.", 740, "pointing", 640)
c("three_titles", "coral", "Search tip", "One job.<br>Three titles.", 132,
  "Search for the work, not only the name.", 500,
  EX + "Support lead<br>Customer care manager<br>" + F("Client experience lead"), 660, "pointing", 640)
c("not_a_question", "cobalt", "Message craft", "&ldquo;Thoughts?&rdquo; isn&rsquo;t a question.", 116,
  "It&rsquo;s homework.", 510,
  EX + f"&ldquo;Is the backlog {F('people or process?')}&rdquo;", 660, "thinking", 640)
c("thank_you_line", "ink", "After the interview", "Thank them for one thing.", 108,
  "Not for their time. For something they said.", 500,
  EX + f"&ldquo;You said the handoff breaks on Fridays. {F('I kept thinking about it.')}&rdquo;", 700, "waving", 650)
c("like_a_family", "coral", "Interview decoder", "&ldquo;We&rsquo;re like a family here.&rdquo;", 116,
  "Lovely. Who does the dishes?", 510,
  f"Ask: {F('what happens')} when it gets busy?", 700, "waiting", 640)
c("reply_tomorrow", "lime", "Got a no today?", "Reply tomorrow.", 126,
  "Tonight, close the laptop.", 440,
  "Tomorrow, two lines: thank you, and which job you&rsquo;d like to hear about next.", 660, "waving", 640)
c("count_conversations", "cobalt", "Month-end", "Count conversations, not applications.", 98,
  "One is a number. The other one can write back.", 560,
  f"How many {F('people')} heard from you this month?", 790, "celebrating", 660)

if __name__ == "__main__":
    only = sys.argv[1:]
    jobs = [j for j in b.jobs if not only or os.path.basename(j["png"])[:-4] in only]
    jf = os.path.join(b.TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
