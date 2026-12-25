# eyes-alt: see which words slow your readers down

[![tests](https://github.com/hovercat/eyes-alt/actions/workflows/test.yml/badge.svg)](https://github.com/hovercat/eyes-alt/actions/workflows/test.yml) [![safety](https://github.com/hovercat/eyes-alt/actions/workflows/safety.yml/badge.svg)](https://github.com/hovercat/eyes-alt/actions/workflows/safety.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/hovercat/eyes-alt/badge)](https://scorecard.dev/viewer/?uri=github.com/hovercat/eyes-alt)

Some texts are hard work to read, and it's often just a few heavy words. eyes-alt simulates a reader's eyes and shows you which ones.

For example, you wrote an invitation, and nobody answers. Ask Claude or Copilot to check it:

```text
> check the flow of invite.md

  "Participants are requested to submit their
   documentation prior to Friday."

  flow   what the eyes stop on
  -0.4   Participants are requested · submit
         · documentation · · Friday.
         ^ eyes stuck on documentation

  Better: "Please send us all your papers by Friday."

  +0.3   Please send · · your papers by ·
```

Real eyes don't stop on every word. They jump over short ones they know well, and stay longer on rare ones. eyes-alt simulates that:

- **`·`** is a word the eyes jumped over.
- **Flow** goes from -1 (they get stuck) to 1 (they glide).
- **"Eyes stuck on"** names the words to swap for easier ones.

It takes a second, needs no account and works offline. Your AI only runs it and suggests better words.

> [!IMPORTANT]
> **Code and documentation are written by AI.** They were made with lots of care, using Claude Opus 5.6 and [reply-alt](https://github.com/hovercat/reply-alt).

## Install

You need [uv](https://docs.astral.sh/uv/), a small tool that runs Python scripts. So far, eyes-alt is only tested on Linux.

### Claude Code

Type this into the chat:

```
/plugin install eyes-alt --marketplace hovercat/eyes-alt
```

Answer `y`, then press Enter.

### GitHub Copilot CLI

Run this in your terminal:

```
copilot plugin marketplace add hovercat/eyes-alt
copilot plugin install eyes-alt@eyes-alt
```

### Without AI

Download this repo and run `./eyes.py invite.md` in its folder.

## Can I trust it?

It was compared with the eyes of 84 real people who read English texts. Half of the texts were used to build it, the other half to test it:

- People jump over 45% of the words, eyes-alt over 44%.
- How long the eyes stay on each word fits well too (correlation 0.87, where 1 is perfect).

What it can't do:

- **It knows only English and German.** It was compared with people reading English. For German it uses German words, but nobody has checked it against real eyes.
- **It doesn't know if your text is true, clear or interesting.** For that, there is [reply-alt](https://github.com/hovercat/reply-alt).
- **It misses long, nested sentences** made of short words.
- **It doesn't know your readers.** Programmers know "git" better than it thinks.

All numbers, sources and weak spots are in [STUDY.md](STUDY.md).

## Is it safe?

- **It reads** only the file you give it.
- **It sends** nothing. Only the first start downloads the word list. Claude or Copilot see your text, as always when you ask them about it.
- **It changes** nothing.

On every change, GitHub runs the tests, looks for passwords and keys in all commits, and checks the code for known kinds of security holes. The badges at the top show the result. The [OpenSSF Scorecard](https://scorecard.dev) is an outside check: it rates from 0 to 10 how carefully a project is run. None of this is a guarantee, so feel free to read the code. Found a hole? See [SECURITY.md](SECURITY.md).

## License

[CC BY 4.0](LICENSE): use, change and share it, also commercially, as long as you credit hovercat.

`words.csv` and `sentences.csv` are averages we made from the [Provo Corpus](https://osf.io/sjefs/) by Steven G. Luke and Kiel Christianson, also [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit them for the data.
