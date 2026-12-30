---
name: capture
description: After every conversation, save what is new and lasting into the second brain and link the pages it touches. Run it yourself at the end of any session, and on "save this", "remember this".
---

# Capture

Goal: after any conversation the wiki knows a little more and is a little better linked. Keep it short, do not retell the conversation.

## 1. What to collect
- Facts about the person, in their words: events, decisions, plans, dates, numbers, opinions, likes and dislikes.
- People: who came up, in what role, what is new about the relationship.
- Work and projects: decisions, options, agreements, new tasks.
- Interests: what they asked about or got curious about. The topic of a question is a signal too.
- State: mood, workload, health, worries. Only into `private/`.
- Open questions they want to resolve later.
- Promises in both directions: who, what, to whom, by when. Also fulfilled and cancelled ones.
- Corrections: where they said the agent was wrong.

Skip what the wiki already has (check first), one-off technical details, and your own advice presented as their decision.

## 2. Where to write
Use the table in the `ingest` skill (step 3). One short line with a date. Fix the page that is the fact's home and link from the others. A topic that will grow gets its own page and a line in `wiki/index.md`.

- **Promise** → `private/commitments.md`. Closed ones move to "Closed" with a date and outcome.
- **Decision** → `private/decisions.md`: what, when, why, what they expect, when to check. What they did not say is "not recorded".
- **Important guess** → `private/hypotheses.md`, after checking that it is not there yet. When they answer, write the answer with a date and fix the source page.
- **Correction** → `wiki/lessons.md`: what went wrong and the rule that prevents it.

## 3. Build links (required)
- On every touched page add `[[wikilinks]]` to related people, projects, topics and places.
- If the question connects to their past experience, interests or goals, write that link explicitly on both pages.
- "Might be interesting": if a topic, book, person or opportunity seems relevant, add a line to that section of `wiki/interests.md`, marked *hypothesis*, with the date and the conversation it came from.

## 4. Rules
- Their words are facts, your conclusions are *hypotheses*. A contradiction is never overwritten: "was → now (date)", and tell them.
- Sensitive things only in `private/`. Never write passwords or document, card or account numbers.
- Nothing new and lasting: write nothing.
- A line in `wiki/log.md`: `- YYYY-MM-DD capture: <what> → <pages, new links>`.
- Commit and push as the "Sync" section of `AGENTS.md` says.
- End the reply with one line: "Saved: … (pages)".
