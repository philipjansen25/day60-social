# LinkedIn company page IDs

**Rule (Philip via HQ, Wed Dec 2, 2026, his words: "yes. I want linkedin posts tagging all companies mentioned in the post").** Every LinkedIn post tags every company or organization it names, once, on its first mention: H Company on H posts, any company named in an H article, ClickUp, Deel and Google in Phil's story, research sources, partners, MoltSets, Day60. People are never tagged. Facebook and Instagram are unchanged. This replaces Nov 26's "tag other companies only with an ID listed here": Social now finds the ID.

**How Social finds an ID.** Open the company's own website and take its LinkedIn link (usually the footer). If that fails, open its public LinkedIn company page once with the honest fetcher; never log in. The numeric ID is the number in that page's "See jobs" link (`f_C=`) or "View all employees" link (`facetCurrentCompany`). When those links list several numbers (a parent and its affiliated pages) and the page doesn't say which is its own, the row stays **pending** and HQ is told. Never guess an ID, and never drop or reword a mention to avoid tagging.

**How it's used.** `scripts/library/gen.py` reads the table below and gives every LinkedIn post that isn't posted an `annotations` list: one entry per company it names, on the first match of a Match text (whole word, case as written), as Buffer needs it: `{id, entity: "urn:li:organization:<id>", vanityName, localizedName, link, start, length}`, with `start` counted by code on the exact text. `scripts/check-library.mjs` fails a LinkedIn post that names a listed company without its annotation, or whose annotation doesn't sit on the text it claims. A pending row prints a warning instead.

Match texts are separated by " / ". `localizedName` is the name the LinkedIn page shows.

| Company | Match | Page ID | vanityName | localizedName | Source |
|---|---|---|---|---|---|
| Day60 | Day60 | 144030699 | day60 | Day60 | HQ, Nov 26: Buffer's Day60 page channel and the site's config |
| H Company | H Company | 103833400 | h-company-ai | H Company | hcompany.ai footer links linkedin.com/company/h-company-ai; that page's jobs and employees links both carry 103833400 (Social, Dec 2) |
| Amazon Web Services | AWS / Amazon Web Services | 2382910 | amazon-web-services | Amazon Web Services (AWS) | aws.amazon.com showed no LinkedIn link; the public page linkedin.com/company/amazon-web-services: jobs and employees links both 2382910 (Social, Dec 2) |
| NVIDIA | NVIDIA | 3608 | nvidia | NVIDIA | nvidia.com footer ("Follow NVIDIA") links linkedin.com/company/nvidia; that page's jobs link f_C=3608 (Social, Dec 2) |
| ClickUp | ClickUp | 12949663 | clickup-app | ClickUp | clickup.com footer links linkedin.com/company/12949663; linkedin.com/company/clickup-app shows "ClickUp" with jobs and employees links both 12949663 (Social, Dec 2) |
| Deel | Deel | 18922914 | deel | Deel | deel.com/about-us returned 404; the public page linkedin.com/company/deel: jobs link f_C=18922914 (its employees link also lists 92830190 and 67294623, affiliated pages) (Social, Dec 2) |
| Product Hunt | Product Hunt | 9107952 | producthunt | Product Hunt | producthunt.com/about footer links linkedin.com/company/producthunt; employees link 9107952 (Social, Dec 2) |
| Gong | Gong | 10454372 | gong-io | Gong | gong.io footer links linkedin.com/company/gong-io; jobs and employees links both 10454372 (Social, Dec 2) |
| Hunter | Hunter | 11347551 | hunterio | Hunter.io | hunter.io footer links linkedin.com/company/hunter-io, which redirects to hunterio; employees link 11347551 (Social, Dec 2) |
| Smartlead | Smartlead | 82542152 | smartlead-ai | Smartlead | smartlead.ai homepage structured data (sameAs) links linkedin.com/company/smartlead-ai; employees link 82542152 (Social, Dec 2) |
| Woodpecker | Woodpecker | 6387173 | woodpecker-co | Woodpecker.co | woodpecker.co footer links woodpecker.co/linkedin, which redirects to linkedin.com/company/woodpecker-co; employees link 6387173 (Social, Dec 2) |
| Robert Half | Robert Half | 1681 | robert-half-international | Robert Half | roberthalf.com footer links linkedin.com/company/robert-half-international; jobs link f_C=1681 (its employees link also lists 8207177) (Social, Dec 2) |
| Federal Reserve Bank of New York | Federal Reserve Bank of New York / New York Fed | 2788 | federal-reserve-bank-of-new-york | Federal Reserve Bank of New York | newyorkfed.org footer links linkedin.com/company/federal-reserve-bank-of-new-york; jobs link f_C=2788 (Social, Dec 2) |
| MoltSets | MoltSets | 113232052 | moltsets-contact-data | MoltSets | moltsets.com footer links linkedin.com/company/moltsets-contact-data; employees link 113232052 (Social, Dec 2) |
| Google | Google | pending | google | Google | linkedin.com/company/google: the jobs link lists 16140, 791962, 89982912, 17876832 and 1441, and the page doesn't say which is its own. HQ to confirm (Dec 2) |
| LinkedIn | LinkedIn | pending | linkedin | LinkedIn | linkedin.com/company/linkedin: the jobs and employees links list 2587638, 39939 and 1337, and the page doesn't say which is its own. HQ to confirm (Dec 2) |

Not tagged: products and places (the Chrome Web Store; in "AWS European Sovereign Cloud" the tag sits on "AWS"), people (Gautier Cloix and anyone else), and Huntr, a competitor (playbook §10b: never named in social posts; LI-target's "(Huntr, 2025)" source is flagged to HQ, Dec 2).

Example annotation, Day60 (`start` is the index of the first "Day60" in the text):
`{"id":"144030699","entity":"urn:li:organization:144030699","link":"https://www.linkedin.com/company/144030699","vanityName":"day60","localizedName":"Day60","start":<index>,"length":5}`
