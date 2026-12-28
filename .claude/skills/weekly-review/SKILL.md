---
name: weekly-review
description: Weekly review. Process the inbox, sum up the week from the journal, update Now, check the brain. Use on "weekly review", on Sundays.
---

# Weekly review

1. Run the `ingest` skill on `raw/inbox/`, then `sync` if services are connected.
2. Read the journal entries of the last 7 days.
3. Give a short summary: what happened, recurring themes, what moved on the goals in `wiki/now.md`, what is stuck. On a separate line: promises from `private/commitments.md` that are overdue or due next week, in both directions. Then decisions from `private/decisions.md` whose check date has come: what was expected and what happened.
4. Propose changes to `wiki/now.md` (skill `update-now`); apply after a yes.
5. Run the `lint` skill and show only what matters.
6. Ask one short question. By default it is an unanswered guess from `private/hypotheses.md`; write the answer there.
