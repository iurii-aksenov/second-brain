---
name: chat-import
description: Add an exported personal chat (Telegram Desktop, HTML) to the second brain. The text goes to private/raw/messages/, a summary of the relationship and agreements to private/messages/. Use on "add my chat with…", "here is the export".
---

# Chat import

1. Keep the original export outside git (cloud drive or disk). Do not delete it. If photos or videos were not exported, say how many.
2. Voice messages, if there are any (macOS with Apple silicon, nothing leaves the computer):
   `uv run scripts/transcribe-voice.py <export folder> <voice.json> <language code>`
3. Text:
   `python3 -I scripts/import-telegram-chat.py <export folder> <name> "<name in chat>=<short name>" ... [--voice=<voice.json>]`
4. Run `python3 scripts/check-secrets.py` on the new files. Then read the lines near words like "password", "code" and "address" yourself: masks do not catch everything.
5. Read the whole chat and write `private/messages/<name>.md`: timeline, money and promises with dates, how the two people talk, hypotheses apart, questions to ask. Say what the chat cannot show (calls, meetings).
6. Compare with the wiki. Check a contradiction in the chat to the end before writing about it. Put facts into their homes: promises, money, the person's page.
7. Leave out the other person's health and intimate details, document numbers and confidential work.
8. A line in `wiki/log.md`. Reply with 3 to 5 main findings.

The other person did not agree to be in your notes. Keep this folder private and do not quote them to others.
