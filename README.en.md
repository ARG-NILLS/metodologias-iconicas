# Metodologías icónicas

**An Agent Skill for talking and working with historical figures.** Ask Einstein, Marie Curie, Steve Jobs or Charlie Munger to look at your problem. Each one comes with their methods and mental models, their way of speaking and a source for every claim.

[Español](README.md) · **English**

The files are written in Spanish. The skill answers in the language you write in.

## Install

Ask your agent, if it can install skills:

```text
Install this skill for me: https://github.com/ARG-NILLS/metodologias-iconicas
```

Or do it yourself in Claude Code:

```sh
claude plugin marketplace add ARG-NILLS/metodologias-iconicas
claude plugin install metodologias-iconicas@arg-nills
```

For other tools that read [Agent Skills](https://agentskills.io), use the [skills CLI](https://github.com/vercel-labs/skills) with `ARG-NILLS/metodologias-iconicas`.

We test it in Claude. If you use it elsewhere, [tell us how it went](https://github.com/ARG-NILLS/metodologias-iconicas/issues).

## Try it

| To | Say |
| --- | --- |
| Cut a plan down | "Elon, review my plan and remove what we don't need" |
| Find the risk | "Munger, how does this fail?" |
| Choose | "Steve, I have five ideas. Leave me one" |
| Reply to a hard email | "Lincoln, help me answer this" |
| Hear two views | "Have Bezos and Nightingale look at my launch" |
| Just talk | "Talk to me like Marie Curie" |
| Check a quote | "Did Einstein really say this?" |

If you don't name anyone or ask for a method, the skill stays out of the way. Say "exit" to end a conversation.

## Who is in

<!-- personajes:inicio -->
🎩 Abraham Lincoln · 💡 Albert Einstein · 🏺 Aristotle · 🪁 Benjamin Franklin · 🌀 Carl Jung · 🐢 Charles Darwin · 🧩 Charlie Munger · 🎋 Confucius · 🚀 Elon Musk · 🏮 Florence Nightingale · ⚡ Friedrich Nietzsche · 📦 Jeff Bezos · 🕊️ Jesus · 🏔️ José de San Martín · 🎨 Leonardo da Vinci · 🏛️ Marcus Aurelius · 🧪 Marie Curie · 🔌 Nikola Tesla · 🫀 René Favaloro · ⚛️ J. Robert Oppenheimer · 🍎 Steve Jobs · 🏭 Taiichi Ohno · 🏰 Walt Disney · 🔍 Sherlock Holmes
<!-- personajes:fin -->

Sherlock Holmes is fiction, so each of his methods comes with a real case that backs it up.

## How far to trust it

- Methods are marked ✅ when the person said or wrote it, and 🟡 when someone else reports it.
- Each file lists what not to copy from that person, and famous quotes they never said.
- Replies are written by the AI. They are not quotes from the real person.
- For living people, the skill uses only public statements and public facts, with a date.

## Privacy and support

- The skill doesn't collect or send your data. It is a set of text files your AI reads. Your chats stay in the AI you use, under its own rules.
- It reads `contexto.md` only if you created it. The file stays in your folder.
- The only program is [`scripts/armar.py`](skills/metodologias-iconicas/scripts/armar.py). It runs when you add or change a character, writes inside the skill folder and never goes online.
- The characters are AI. The people and brands we name are not involved and don't endorse this.
- What they say about health, law or money doesn't replace a professional.

Something wrong? [Open an issue](https://github.com/ARG-NILLS/metodologias-iconicas/issues). For a security problem, see [SECURITY.md](SECURITY.md).

New people join every week. See [what's new](NOVEDADES.md) (in Spanish) or [suggest someone](https://github.com/ARG-NILLS/metodologias-iconicas/issues/new?template=personaje.yml).

---

Made by [**ARG-NILLS**](https://github.com/ARG-NILLS) · [MIT license](LICENSE)
