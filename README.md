# second-brain

A template for a personal knowledge base that AI agents keep up to date. You drop raw notes in, the agent turns them into a small wiki about you: who you are, what is going on now, your work, people, interests. Any agent (Claude Code, Cursor, Codex) reads it before giving advice, so the advice takes your whole situation into account.

The pattern is Andrej Karpathy's "LLM wiki": the person adds raw material, the agent maintains the wiki. I run my own copy of this every day in Obsidian. This repository is the same setup with my personal content removed.

## How it works

```
raw/inbox/     you drop notes, chat exports, documents here
raw/processed/ the agent moves them here after processing (raw/ is never edited)
wiki/          the agent writes the wiki: now.md, me.md, work/, people/, interests.md
private/       health, psychology, journal, money; kept apart from the rest
.claude/skills procedures the agent follows (capture, ingest, ask, lint, ...)
AGENTS.md      the rules every agent reads first
```

The key habit is **capture**: at the end of every conversation the agent writes down whatever new and lasting it learned (facts, decisions, plans, people, promises) and links the pages it touched. One line in the reply tells you what was saved. After a few weeks the agent knows the context you would otherwise repeat in every chat.

## Skills

| Skill | When |
|---|---|
| `capture` | After every conversation, without being asked |
| `ingest` | "Process the inbox", "add this to my brain" |
| `ask` | "What did I think about…", "advise me given everything" |
| `journal` | "Add to my journal" |
| `update-now` | "Things changed at work", "update Now" |
| `weekly-review` | Once a week: inbox, journal, Now, lint |
| `lint` | Contradictions, stale pages, broken links, secrets |

The skills follow the [Agent Skills](https://agentskills.io) format. Claude Code picks them up from `.claude/skills`, other agents read `.agents/skills` (a link to the same folder).

## Rules that matter most

- **Your words are facts, the agent's conclusions are hypotheses** and are marked as such.
- **Nothing outdated is deleted.** It moves to a "History" section: "was → now (date)".
- **raw/ is append-only.** Corrections go to the wiki with a link to the source.
- **Sensitive things live only in private/.** The wiki links to them or states a general conclusion.
- **No passwords, card numbers, IBANs or ID numbers anywhere.** `scripts/check-secrets.py` runs as a git pre-commit hook and blocks them.
- **Contradictions are never overwritten silently.** The agent notes both versions and asks you.

## Start

1. Use this template, then make your copy private: it will hold your life.
2. Fill in the placeholders in `AGENTS.md` (your name, language, how you like to be spoken to).
3. Install the secrets hook:
   ```bash
   ln -s ../../scripts/check-secrets.py .git/hooks/pre-commit
   ```
4. Open the folder in Obsidian if you like reading it as a graph, and in Claude Code or Cursor to work with the agent.
5. Tell the agent about yourself, or drop old notes into `raw/inbox/` and say "process the inbox".

## License

MIT
