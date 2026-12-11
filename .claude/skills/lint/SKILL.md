---
name: lint
description: Health check of the second brain: contradictions, stale pages, broken links, orphans, unprocessed inbox, secrets. Use on "check my brain", "lint", once a week.
---

# Lint

Report as a list. Change nothing without a yes, except broken links and the index.

1. Stale: `wiki/now.md` older than 30 days by `updated:`; deadlines that have passed.
2. Contradictions between pages (numbers, dates, statuses). Quote both places.
3. Broken `[[links]]` and pages nothing links to (except index and log).
4. `wiki/index.md` lists every page with a current description.
5. Every page has title, description, updated, sources in the frontmatter.
6. How many files wait in `raw/inbox/`.
7. Privacy: no health, psychology or journal content in `wiki/` or `raw/`; run `python3 scripts/check-secrets.py` on all files.
8. Gaps: important topics without a page, people who come up often.

Finish with a line in `wiki/log.md`: `- YYYY-MM-DD lint: N issues`.
