# second-brain

A template for a personal knowledge base that AI agents keep up to date. You drop raw notes in, the agent turns them into a small wiki about you: who you are, what is going on now, your work, people, promises, decisions. Any agent (Claude Code, Cursor, Codex) reads it before giving advice, so the advice takes your whole situation into account.

The pattern is Andrej Karpathy's "LLM wiki": the person adds raw material, the agent maintains the wiki. I use my own private copy every day in Obsidian. This repository holds the same setup without any of my content. Everything here is an empty form.

## How it works

```
raw/inbox/      you drop notes, chat exports, documents here
raw/processed/  the agent moves them here after processing (raw/ is never edited)
raw/archive/    old vaults and exports, read only
wiki/           now.md, me.md, interests.md, lessons.md, people/, work/, projects/
private/        health, psychology, journal, money, promises, decisions, guesses
.claude/skills  procedures the agent follows
AGENTS.md       the rules every agent reads first
```

The key habit is **capture**: at the end of every conversation the agent writes down whatever new and lasting it learned and links the pages it touched. One line in the reply tells you what was saved. After a few weeks the agent knows the context you would otherwise repeat in every chat.

## Skills

| Skill | When |
|---|---|
| `capture` | After every conversation, without being asked |
| `ingest` | "Process the inbox", "add this to my brain" |
| `sync` | "Sync my services": calendar, mail, documents, notes |
| `ask` | "What did I think about…", "advise me given everything" |
| `journal` | "Add to my journal" |
| `update-now` | "Things changed at work", "update Now" |
| `weekly-review` | Once a week: inbox, services, journal, promises, decisions, Now |
| `lint` | Contradictions, stale pages, broken links, secrets |
| `brain-test` | After changing rules: does the agent still answer correctly? |
| `chat-import` | "Add my chat with…" from a Telegram export, secrets hidden |
| `therapy-session` | A short summary of a session, recorded with consent |
| `interview-prep` | One page before the call, a mock interview, lessons after it |
| `twin` | "What would I do", "talk to me as me" |

The skills follow the [Agent Skills](https://agentskills.io) format. Claude Code picks them up from `.claude/skills`, other agents read `.agents/skills` (a link to the same folder). Delete the ones you do not need.

## Registers

Four tables do most of the work, because many skills read and write them.

- **Commitments.** Who promised what to whom, in both directions, by when.
- **Decisions.** What you decided, why, what you expected, when to check. The weekly review brings back the ones whose date has come.
- **Hypotheses.** The agent's guesses about you. It asks about one at a time and writes your answer.
- **Lessons.** Every correction you make becomes a rule.

## Several agents, one base

Claude Code, Codex, Cursor and your phone can all work with the same files. Git is how they stay in step: every agent pulls before it starts, commits only its own files and pushes when it is done. One agent writes at a time, the others read. The log merges by union (`.gitattributes`), so two entries do not conflict.

## Rules that matter most

- **Your words are facts, the agent's conclusions are hypotheses** and are marked as such.
- **One fact, one home.** A sum, a status or a deadline lives on one page, the others link to it.
- **Nothing outdated is deleted.** It moves to a "History" section: "was → now (date)".
- **raw/ is append-only.** Corrections go to the wiki with a link to the source.
- **Sensitive things live only in private/.** The wiki links to them or states a general conclusion.
- **No passwords, card numbers, IBANs or ID numbers anywhere.** `scripts/check-secrets.py` runs as a git pre-commit hook and blocks what it recognizes.
- **Contradictions are never overwritten silently.** The agent notes both versions and asks you.
- **Input without chores.** Write when you want, in any form. No daily forms, no reminders.

## Ideas borrowed from building apps with AI

I lead a team that builds mobile apps with AI agents, and the same habits work for a personal base. More about them in [How I work](https://github.com/iurii-aksenov/iurii-aksenov/blob/main/how-i-work.md).

| At work | Here |
|---|---|
| The agent sees the same data as the team, through connected services | `sync` reads your calendar, mail and documents. Read only |
| A mistake becomes a rule in a file, because an agent does not remember the last task | `wiki/lessons.md`, read at the start of every session |
| Where possible, a rule gets a check that needs no AI | `check-secrets.py` and `check-brain.py` |
| Changed instructions are tested on a set of cases | `brain-test` |
| The reviewer has not seen the work | `brain-test` answers in a fresh session without the expected answers |
| A person decides, the agent proposes | Drafts are sent by you, decisions are yours |

## Connect your services

In Claude Code, connectors you turned on in claude.ai or MCP servers you added are available to the agent. Start with the calendar: it gives the most facts for the least noise. Then mail and documents. Give read access where the service lets you choose. Your notes go to the AI provider you use, so check its data settings first.

## Start

1. Download the files (Code → Download ZIP) into a new **private** repository: it will hold your life. A fork of a public repository is public, so do not fork.
2. Fill in the placeholders in `AGENTS.md` (your name, language, how you like to be spoken to).
3. Install the secrets hook:
   ```bash
   ln -s ../../scripts/check-secrets.py .git/hooks/pre-commit && chmod +x scripts/check-secrets.py
   ```
4. Open the folder in Obsidian if you like reading it as a graph, and in Claude Code or Cursor to work with the agent.
5. Tell the agent about yourself, or drop old notes into `raw/inbox/` and say "process the inbox".
6. Write ten questions in `private/brain-test.md` where a wrong answer would hurt. Run `brain-test` after you change the rules.

## Scripts

| Script | What it does |
|---|---|
| `check-secrets.py` | Finds passwords, keys, card numbers, IBAN, Emirates ID in staged files. Add the formats of your country |
| `check-brain.py` | Broken links, orphan pages, missing frontmatter, stale "Now", waiting inbox |
| `import-telegram-chat.py` | Telegram Desktop export to text, secrets hidden |
| `transcribe-voice.py` | Voice messages to text on a Mac with Apple silicon, nothing is uploaded |

## License

MIT
