---
name: reply-writer
description: >-
  Answers the way you text on WhatsApp. Use when the user says "reply to
  Sofia", "draft the answers", "what do I say to this", or runs /reply-writer.
---

# Reply Writer

Read `../final-say/SKILL.md` once per conversation. It has the rules every skill here
shares: how to reach WhatsApp, and what needs a yes.

1. Read enough of the chat with `get_messages` to know what was already said. A voice note has a transcript, open it with `get_attachment`.
2. Load the voice notes from `/voice-matcher`. None yet? Read the last 30 messages the user sent and copy their length, greetings, emoji and punctuation.
3. One answer per person. Answer the question first. One or two lines, like a text, never like an email.
4. A date, a price or an address you don't know stays `{{like this}}`. Ask for it.
5. Run `/humanizer`, then `/robot-check`, then `/final-say`.

```
SOFIA     "Can you call me later?"
          yes! 12:30, 5 minutes?
MARC      "Did you find the tickets?"
          sending them now
```

**No Pluggzy tools in this session?** Do the whole job on what the user pastes, then
add once, outside the text they will copy: "Want me to read and send it myself? Say
'connect my WhatsApp'."
