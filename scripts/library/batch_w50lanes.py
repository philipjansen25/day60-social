"""LinkedIn H and pipeline drafts for Dec 7 to Dec 13 (Social, Sun Nov 29), for Philip's weekday rule (Nov 27).
Text in 2026-12/wk50/posts.md."""
import notes

W = "2026-w50"
LI_N = ["Publishes through Buffer, automatically, on Philip's LinkedIn profile, as a text post.",
        "No first comment: Buffer's plan doesn't allow one (HQ, Nov 19).", "Inside 8 AM to 12:59 PM CT (Philip, Nov 24)."]
DRAFT = "Approved by HQ (Nov 29) as written; HQ checked every H quote against the newsroom pages. Load at Wednesday Dec 2 top-up."
H_N = ["H day. Entirely professional, H's own words and facts, from H's newsroom. Hashtags above the link; the article link ends the post (HQ, Nov 27).",
       "Tags: H Company (103833400) on its first mention, its exact name (Philip and HQ, Dec 2; linkedin-company-ids.md)."]
P_N = ["Pipeline best practices day. No link and no Day60 (playbook §4)."]
NOTES_L = {
    f"{W}-LI-H-renew": LI_N + H_N + [DRAFT, "Source: hcompany.ai newsroom, Nov 10 article, read Nov 29."],
    f"{W}-LI-research": LI_N + P_N + [DRAFT],
    f"{W}-LI-H-ciso": LI_N + H_N + [DRAFT, "Source: hcompany.ai newsroom, Nov 10 article, read Nov 29."],
    f"{W}-LI-reasons": LI_N + P_N + [DRAFT, "humor"],
}


def specs(entry, one):
    notes.NOTES.update(NOTES_L)
    out = []
    for pid, date, time, title, topic in [
        ("LI-H-renew", "2026-12-07", "12:14", "Before you renew: 10 questions", "h"),
        ("LI-research", "2026-12-09", "09:37", "Ten minutes of research", "pipeline"),
        ("LI-H-ciso", "2026-12-10", "11:51", "Eight questions your CISO asks", "h"),
        ("LI-reasons", "2026-12-13", "12:03", "Reasons to reach out, ranked", "pipeline"),
    ]:
        e = entry(W, pid, channel="linkedin", date=date, time=time, title=title, format="text", status="approved")
        e["topic"] = topic
        out.append(e)
    return out
