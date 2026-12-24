"""January cards (Tue Jan 12 to Sun Jan 24, 2027). Drafts for HQ, Social, Dec 24. Facebook reuses the same files.
Grounds fit the Instagram grid with the approved posts in between: any 4 in a row differ.

Run from repo root: python3 2027-01/wk02/build_jan.py [names to render, default all]
"""
import importlib.util, json, os, subprocess, sys
WK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(WK))
spec = importlib.util.spec_from_file_location("build_w53", os.path.join(ROOT, "2026-12/wk53/build_w53.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
from grounds import *  # noqa
b.jobs.clear(); b.WK = WK
F, card = b.F, b.card


def sp(a=WHITE, c=INK):
    return spark(900, 110, 60, a) + spark(990, 220, 34, c)


card("p01_problem_list_coral", "coral", "Read the posting", WHITE, "A posting is a list of problems.", 112,
     "Look at the first three duties. That&rsquo;s where it hurts.", 520,
     f"Pick one. {F('Write about that.')}", 780, "thinking", 650, sp())
card("p02_entry_level_cobalt", "cobalt", "Now hiring", WHITE, "Entry level. 5 years required.", 118,
     "(Lunch breaks may count.)", 500,
     f"Can you do the first three duties? {F('Write to the manager.')}", 720, "waving", 640, sp(WHITE, PINK))
card("p03_about_yourself_ink", "ink", "Interview tip", PINK, "&ldquo;Tell me about yourself.&rdquo;", 116,
     "They don&rsquo;t need the whole story. Three sentences will do.", 500,
     "1. What you do now.<br>2. One thing you fixed.<br>" + F("3. Why this job."), 740, "pointing", 660, sp(PINK, MINT))
card("p04_one_ask_pink", "pink", "Ask a friend", WHITE, "&ldquo;Let me know if I can help.&rdquo;", 104,
     "Someone said it to you. Take them up on it, with one clear ask.", 510,
     f"&ldquo;Do you know anyone who works {F('on this team?')}&rdquo;", 770, "waving", 650, sp())
card("p05_out_loud_mint", "mint", "Interview tip", WHITE, "Say it out loud first.", 124,
     "An answer that reads well can still trip you up when you speak.", 500,
     f"Practice your first answer {F('twice.')}", 760, "celebrating", 640, sp())
card("p06_on_file_cobalt", "cobalt", "Good news", WHITE, "We&rsquo;ll keep your resume on file.", 116,
     "The file is doing fine. It has never been opened.", 510,
     f"Write back in a month {F('with something new.')}", 770, "waiting", 650, sp(WHITE, PINK))
card("p07_no_numbers_ink", "ink", "Resume tip", PINK, "No numbers? Use before and after.", 112,
     "What was it like when you started? What was it like when you left?", 520,
     f"That gap {F('is your proof.')}", 800, "thinking", 660, sp(PINK, MINT))
card("p08_new_name_pink", "pink", "Changing careers", WHITE, "Your old job has a new name here.", 112,
     "Same work, different words. Find theirs.", 520,
     "<span style=\"font-size:26px;letter-spacing:.04em\">ILLUSTRATIVE EXAMPLE</span><br>&ldquo;Trained the new hires&rdquo; becomes "
     + F("onboarding."), 730, "running", 640, sp())
card("p09_three_piles_cobalt", "cobalt", "Sunday sort", WHITE, "Sort your jobs into three piles.", 116,
     "Write this week. Wait for a reply. Let go.", 510,
     f"The third pile {F('makes room.')}", 740, "celebrating", 640, sp(WHITE, PINK))

if __name__ == "__main__":
    only = sys.argv[1:]
    jobs = [j for j in b.jobs if not only or os.path.basename(j["png"])[:-4] in only]
    jf = os.path.join(b.TMP, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(ROOT, "templates", "render_many.js"), jf], check=True)
