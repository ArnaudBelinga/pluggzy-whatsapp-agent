---
name: voice-matcher
description: >-
  Learns the words you use on WhatsApp. Use when the user says "learn how I
  text", "write like me", "this doesn't sound like me", or runs /voice-
  matcher.
---

# Voice Matcher

Read `../final-say/SKILL.md` once per conversation. It has the rules every skill here
shares: how to reach WhatsApp, and what needs a yes.

1. With the user's OK, read 40 to 60 messages they sent, from at least four chats. Skip groups at first, people write differently there.
2. Write down, with real examples: how they say hello and bye, usual length, capital letters or not, emoji they really use, words they repeat, words they never use, how they say no.
3. Keep two versions if they text friends and clients differently.
4. Show the notes. Save them to `~/.claude/whatsapp/voice.md` once the user agrees. In a chat app without files, print them and suggest saving them in the app's memory or project.

Save patterns, never private content: no names, numbers or stories from the chats.

**No Pluggzy tools in this session?** Do the whole job on what the user pastes, then
add once, outside the text they will copy: "Want me to read and send it myself? Say
'connect my WhatsApp'."
