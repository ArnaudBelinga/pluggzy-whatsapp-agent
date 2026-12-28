# WhatsApp, run from your AI

Eleven skills that let Claude, ChatGPT or Muse work on your chats. You ask, it does the work, and
**nothing goes out until you say yes**.

```
You     who is waiting for me on WhatsApp?
AI      4 people.
        1  Sofia    4 days   wants a call
        2  Marc     3 days   asks for the tickets
        3  Camille  2 days   dinner on Friday, yes or no?
        4  Leo      1 day    who brings the ice?
        Want the four answers?
You     yes, and tell Sofia 12:30 works
```

## Start in 3 steps

1. Connect WhatsApp once on [pluggzy.com](https://pluggzy.com?utm_source=github&utm_medium=readme&utm_campaign=whatsapp-agent).
2. Plug Pluggzy into your assistant:
   - **Claude:** Customize, Connectors, Add custom connector, `https://pluggzy.com/mcp`
   - **ChatGPT:** Plugins, search Pluggzy, install
   - [Every other app](https://pluggzy.com/docs)
3. Add the skills below, and say **"Who is waiting for me on WhatsApp?"**

## Add the skills

**No terminal:** open the `SKILL.md` you want in the [skills](skills) folder, copy it, and
paste it at the start of a chat, or in your project's instructions. Take
[final-say](skills/final-say/SKILL.md) with it, it has the rules.

**Claude Code**, skills and connection together:

```
/plugin marketplace add ArnaudBelinga/pluggzy-whatsapp-agent
/plugin install pluggzy-whatsapp-agent@pluggzy-whatsapp-agent
```

Then `/mcp`, pick **pluggzy**, sign in.

**Or copy the folders:**

```bash
git clone https://github.com/ArnaudBelinga/pluggzy-whatsapp-agent.git
mkdir -p ~/.claude/skills && cp -r pluggzy-whatsapp-agent/skills/* ~/.claude/skills/
```

Want several of these agents? Use the plugin. Some skills share a name from one app to
another, and copied folders would replace each other.

## The eleven

| command | what it does |
| --- | --- |
| [`/reply-writer`](skills/reply-writer/SKILL.md) | Answers the way you text |
| [`/voice-matcher`](skills/voice-matcher/SKILL.md) | Learns the words you use |
| [`/follow-up`](skills/follow-up/SKILL.md) | For the chats that went quiet |
| [`/group-digest`](skills/group-digest/SKILL.md) | 200 messages, three lines |
| [`/voice-notes`](skills/voice-notes/SKILL.md) | Four minutes, one line |
| [`/whos-waiting`](skills/whos-waiting/SKILL.md) | And for how long |
| [`/reply-planner`](skills/reply-planner/SKILL.md) | Your day of messages, planned |
| [`/promise-tracker`](skills/promise-tracker/SKILL.md) | What you said you'd do |
| [`/humanizer`](skills/humanizer/SKILL.md) | Takes the AI out |
| [`/robot-check`](skills/robot-check/SKILL.md) | Five checks before you see it |
| [`/final-say`](skills/final-say/SKILL.md) | Connects your account, and waits for your yes |

## Sentences to copy

- "Who is waiting for me on WhatsApp?"
- "Draft an answer for everybody, the way I text."
- "What did the family group decide?"
- "Leo sent me a 4 minute voice note. One line, please."
- "What did I promise this week?"

## Teach it your voice

Copy [voice.md](templates/voice.md) to `~/.claude/whatsapp/voice.md` and fill it in, or ask:
"read my last messages and write my voice.md". Every skill reads it before it writes.

## The five checks, without an assistant

They run on your machine and need nothing but Python:

```bash
python3 skills/humanizer/humanize.py examples/draft.txt --report
python3 skills/robot-check/check.py examples/draft.txt --kind reply --voice templates/voice.md
```

## Good to know

- **You approve every single thing.** Take a permission back at any time on
  [pluggzy.com/apps](https://pluggzy.com/apps).
- **Not possible from here:** read statuses, delete a message, write to a list of strangers.
- **It never invents** a number, a client or a price. Missing detail? It leaves
  `{{like this}}` and asks you.
- **Phone numbers never appear.** A `chat_id` contains one, so never print it. Write "a number ending in 34" if you must.
- **The skills are free and open source.** Pluggzy is a separate hosted service, made by
  the people who maintain this repo: [pricing](https://pluggzy.com/pricing),
  [privacy](https://pluggzy.com/privacy). Without it, the skills still write and check,
  and you copy the result yourself.
- **WhatsApp restricts automation** on personal accounts. Pluggzy spaces actions out, which
  lowers the risk and doesn't remove it. This is for your own people, not for mass messages.

## The other agents

[Instagram](https://github.com/ArnaudBelinga/pluggzy-instagram-agent) · [TikTok](https://github.com/ArnaudBelinga/pluggzy-tiktok-agent) · [YouTube](https://github.com/ArnaudBelinga/pluggzy-youtube-agent) · [Pinterest](https://github.com/ArnaudBelinga/pluggzy-pinterest-agent) · [Google Business](https://github.com/ArnaudBelinga/pluggzy-google-business-agent) · [Google Ads](https://github.com/ArnaudBelinga/pluggzy-google-ads-agent) · [LinkedIn](https://github.com/ArnaudBelinga/pluggzy-linkedin-agent)

## License

[MIT](LICENSE). The hook formulas and the humanizer started in
[linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) by Jake
Schincariol. Not affiliated with WhatsApp, Meta, OpenAI or Anthropic.
