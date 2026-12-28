---
name: humanizer
description: >-
  Take the AI out of a WhatsApp text: em dashes, stock words, hidden
  characters. Use when the user says "humanize this", "does it sound like AI",
  "remove the em dashes", or before showing any text written by the other
  skills. Runs with /humanizer.
---

# Humanizer

```bash
python3 humanize.py draft.txt -o clean.txt --report
```

Use the full path to this folder. No Python in this app? Apply `slop.json` by hand and
say so.

**The script fixes** hidden characters nobody types, em dashes, curly quotes, and stock
words that have a safe swap ("utilize" to "use"). Links, #hashtags, @mentions, emoji and
`{{placeholders}}` stay as they are.

**It leaves you** the lines marked `CHECK`: "unlock", "leverage", "it's not just X, it's
Y". Rewrite those yourself and keep the meaning. If the user really talks like that,
leave it.

```
before   Embark on a transformative journey — today!
after    I bought the wrong board. It cost me a summer.
```

Three things it must never do:

1. Add a number or a name to sound real. Ask the user for one.
2. Remove what makes the user sound like themselves: slang, a short sentence, an emoji.
3. Promise that a text is "undetectable". Nobody can promise that, and this isn't made
   to hide AI where it has to be declared.
