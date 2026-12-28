---
name: robot-check
description: >-
  Run a WhatsApp text through five checks before the user sees it: dashes,
  stock words, hidden characters, length, their style. Use when the user says
  "check this", "is it ready", "does it sound like me", or before anything
  goes to /final-say. Runs with /robot-check.
---

# Robot Check

```bash
python3 check.py draft.txt --kind reply --voice ~/.claude/whatsapp/voice.md
```

`--kind` is one of: `reply`, `group`. The limits are in `limits.json`.

| check | passes when |
| --- | --- |
| Dashes | no em dash, no double hyphen |
| Stock words | nothing from the list in `../humanizer/slop.json` |
| Hidden characters | none |
| Length | under the limit for this kind of text |
| Your style | none of the words the user never says, no staged phrase |

Five OK: go to `/final-say`. One fails: fix that line, run it again. Two rounds at most,
then write a new draft.

**Your style** reads the line that starts with "I never say" in `voice.md`:

```
I say:        ok so, honestly
I never say:  game-changer, unlock, journey
```

No `voice.md`? It checks the staged phrases only, and says so.

This is a style check that runs on your machine. It isn't an AI detector, and it can't
tell what one would say.
