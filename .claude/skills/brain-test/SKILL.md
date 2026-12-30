---
name: brain-test
description: Test whether an agent answers correctly from the second brain. Use after changing AGENTS.md or a skill, after a big import, and on "test my brain".
---

# Brain test

Rules change, and an agent can get worse without anyone noticing. A small set of questions shows it.

1. Read `private/brain-test.md`: the question, the page with the answer, what must be in the answer, the trap.
2. Answer each question in a fresh session or with a separate agent. It gets only the question and `AGENTS.md`. It must not see the expected answers.
3. Let another fresh agent compare, so the one that answered does not grade itself: right page, required facts, no trap, a link to the source, facts apart from hypotheses.
4. Report "passed N of M" and the failures, one line each.
5. For every failure find the cause: a wrong fact, a missing link in the index, or an unclear rule. Propose the fix and apply it after a yes.
6. Write the result with a date under "Results".

When the person catches a wrong answer in real life, add it here as a new question.
