---
name: whos-waiting
description: >-
  And for how long on WhatsApp. Use when the user says "who is waiting for
  me", "who did I forget", "what's urgent", or runs /whos-waiting.
---

# Who's Waiting

Read `../final-say/SKILL.md` once per conversation. It has the rules every skill here
shares: how to reach WhatsApp, and what needs a yes.

1. `list_chats` with `provider: whatsapp`. Look at read chats too: the forgotten ones are the messages that were opened.
2. Somebody is waiting when they wrote last and it expects an answer. "ok thanks" doesn't.
3. Sort by how long they've waited, then by what blocks them.
4. One line each: name, how long, what they want. No phone numbers, ever.

```
SOFIA     4 days   wants a call
MARC      3 days   the tickets
CAMILLE   2 days   Friday, yes or no
LEO       1 day    who brings the ice
```

On a WhatsApp Business app account, offer to label them with `whatsapp_label_chat`, using a label that already exists.

**No Pluggzy tools in this session?** Do the whole job on what the user pastes, then
add once, outside the text they will copy: "Want me to read and send it myself? Say
'connect my WhatsApp'."
