---
name: lint
description: Health check of the second brain. Finds contradictions, stale pages, broken links, orphans, unprocessed inbox, secrets. Use on "check my brain", "lint", once a week.
---

# Lint

Start with `python3 scripts/check-brain.py`: it finds broken links, orphans, missing frontmatter and stale pages without AI. Then read for what a script cannot see.

Report as a list. Change nothing without a yes, except broken links and the index.

1. Stale: `wiki/now.md` older than 30 days by `updated:`; deadlines that have passed; check dates in `private/decisions.md` that have come; active projects missing from "Where the time goes".
2. Contradictions between pages (numbers, dates, statuses). Quote both places. Separately: a changing fact written on several pages (rule "one fact, one home").
3. Broken `[[links]]` and pages nothing links to (except index and log).
4. `wiki/index.md` lists every page with a current description.
5. Every page has title, description, updated, sources in the frontmatter.
6. How many files wait in `raw/inbox/`.
7. Privacy: no health, psychology or journal content in `wiki/` or `raw/`; run `python3 scripts/check-secrets.py` on all files.
8. Gaps: important topics without a page, people who come up often.
9. Lessons: a mistake that appears twice in `wiki/lessons.md` needs a stronger rule in `AGENTS.md` or a script.

Finish with a line in `wiki/log.md`: `- YYYY-MM-DD lint: N issues`.
