# Second brain of <NAME>

This is the personal context base of <NAME>. The goal: any AI agent knows <NAME> as a whole (background, current life, health, psychology, interests) and gives advice that takes the full picture into account.

Pattern: LLM wiki. <NAME> adds raw material, the agent maintains the wiki.

Language: pages in <LANGUAGE>. File and folder names in Latin, kebab-case.

## Structure

| Folder | What | Who writes |
|---|---|---|
| `wiki/` | The wiki: who I am, now, work, people, interests | agent (<NAME> edits) |
| `raw/inbox/` | New notes and dumps, not processed yet | <NAME> |
| `raw/processed/` | Processed inbox files, by month | agent |
| `private/` | Sensitive: health, psychology, journal, money, therapy | agent + <NAME> |
| `templates/` | Note templates | |
| `.claude/skills/` | Procedures for agents (`.agents/skills` links here) | |
| `scripts/` | Helper scripts | |

## How to talk to <NAME>

- <Language, tone, length. Example: direct and to the point, with actions, no preamble.>
- Know the whole picture and use it in advice. Do not retell the dossier back and do not diagnose.
- <Patterns worth pointing out gently, with a link to `private/psychology.md`.>

## Start of every session

1. Read `wiki/index.md` and `wiki/now.md`.
2. The rest by topic through `wiki/index.md`.
3. Before advice on food, medicine, exercise, sleep or workload, read `private/health.md`.
4. For emotions, decisions, relationships, read `private/psychology.md` and the latest entries of `private/journal.md`.
5. For people, money and agreements, read `private/commitments.md`.

## Rules

1. **Fact vs interpretation.** <NAME>'s words are facts. AI conclusions are marked *hypothesis*. Advice from old assistant chats is not <NAME>'s decision.
2. **Dates.** Every entry has a date (`YYYY-MM-DD` in metadata).
3. **Do not delete outdated facts.** Move them to a "History" section on the same page: "was → now (date)".
4. **raw/ is immutable.** Corrections and conclusions go to `wiki/` with a link to the source.
5. **Privacy.** Health, psychology, journal, money, documents, therapy and intimate details live only in `private/`. The wiki links to them or states a general conclusion. Passwords, card and account numbers, IBANs, passport and ID numbers are stored nowhere; `scripts/check-secrets.py` checks every commit.
6. **No silent overwrites.** If new information contradicts the wiki, note the contradiction and ask.
7. **Capture after every conversation.** At the end of each session the agent runs the `capture` skill without being asked: writes down what is new and lasting, links the touched pages, adds a line to `wiki/log.md`, and ends the reply with one line "Saved: …". If nothing new came up, it writes nothing.
8. The wiki supports <NAME>'s decisions. It does not make them, and it does not interpret therapy in place of a therapist.

## Page format

```yaml
---
title: Now
description: one line, what is here and when to read it
updated: 2026-01-01
sources: [raw/..., private/...]
---
```

Links are `[[wikilinks]]` by file name. Every new page goes into `wiki/index.md`. Every agent action is a line in `wiki/log.md`.

## Operations

Each operation is a skill in `.claude/skills/<name>/SKILL.md`: `capture`, `ingest`, `ask`, `lint`, `journal`, `update-now`, `weekly-review`.
