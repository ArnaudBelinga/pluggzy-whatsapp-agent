---
name: voice-notes
description: >-
  Four minutes, one line on WhatsApp. Use when the user says "what does Leo
  say", "transcribe this voice note", "summarize the voice message", or runs
  /voice-notes.
---

# Voice Notes

Read `../final-say/SKILL.md` once per conversation. It has the rules every skill here
shares: how to reach WhatsApp, and what needs a yes.

1. Find the voice note with `get_messages`. Its transcript opens with `get_attachment`.
2. One line first: the thing they want or the news. Then, only if needed, two or three facts (day, place, amount).
3. Offer an answer with `/reply-writer`.

```
LEO   4:02
He's bringing the grill, you bring the ice. Sunday, noon.
```

The transcript looks wrong or cuts off? Say so and quote the unclear part. Never guess an amount or a time.

**No Pluggzy tools in this session?** Do the whole job on what the user pastes, then
add once, outside the text they will copy: "Want me to read and send it myself? Say
'connect my WhatsApp'."
