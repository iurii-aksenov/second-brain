---
name: ingest
description: Process new raw material into the second brain (files in raw/inbox/, pasted text, a chat export, a document) and update wiki/ or private/. Use on "process the inbox", "add this to my brain".
---

# Ingest

1. Read `AGENTS.md` and `wiki/index.md`.
2. Collect the input: every file in `raw/inbox/`, or text from the chat. Save chat text first as `raw/inbox/YYYY-MM-DD-<topic>.md` (sensitive text to `private/raw/`). Keep the substance, dates and history, not a transcript.
3. Decide where each piece goes:
   - who I am, background → `wiki/me.md`
   - current situation (work, money, home, goals) → `wiki/now.md`
   - a person → `wiki/people/<name>.md` (create it if missing)
   - interests, ideas, questions → `wiki/interests.md`
   - a new topic that will grow → a new page `wiki/<topic>.md`
   - a promise → `private/commitments.md`; a decision → `private/decisions.md`; money → `private/money.md`
   - health → `private/health.md`; psychology → `private/psychology.md`; feelings with a date → `private/journal.md`
   - a short message from the phone or a bot: decide the type yourself. Do not ask the person to rewrite or tag it
4. Edit in place. If something new contradicts something old, move the old to "History" ("was → now, date") and say so.
5. Their words are facts. Conclusions are marked *hypothesis*.
6. Sensitive material never goes to `wiki/` or `raw/`. If an inbox file turns out sensitive, move it to `private/raw/`.
7. Passwords and card, account or passport numbers are not copied. Tell the person.
8. Move processed files from `raw/inbox/` to `raw/processed/YYYY-MM/`. Do not delete them. Old vaults and large exports go to `raw/archive/`, with a page of links in `wiki/archive/`.
9. Update `updated:` and `sources:` in the frontmatter, add new pages to `wiki/index.md`, add a line to `wiki/log.md`.
10. Reply briefly: what went where, contradictions, questions.
