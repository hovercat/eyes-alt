# Eyes that glide

[![tests](https://github.com/hovercat/eyes-alt/actions/workflows/test.yml/badge.svg)](https://github.com/hovercat/eyes-alt/actions/workflows/test.yml) [![safety](https://github.com/hovercat/eyes-alt/actions/workflows/safety.yml/badge.svg)](https://github.com/hovercat/eyes-alt/actions/workflows/safety.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/hovercat/eyes-alt/badge)](https://scorecard.dev/viewer/?uri=github.com/hovercat/eyes-alt)

Uli's idea: people jump from word to word, because they already see the next one. It feels like wind.

> [!IMPORTANT]
> **Code and documentation are written by AI.** They were made with lots of care, using Claude Opus 5.6 and [reply-alt](https://github.com/hovercat/reply-alt).

## Install

Type this into the Claude Code chat:

```
/plugin install eyes-alt --marketplace hovercat/eyes-alt
```

Answer `y`, then press Enter. For GitHub Copilot CLI, run this in your terminal instead:

```
copilot plugin marketplace add hovercat/eyes-alt
copilot plugin install eyes-alt@eyes-alt
```

You also need [uv](https://docs.astral.sh/uv/), a small tool that runs Python scripts. So far it's only tested on Linux.

Then ask Claude or Copilot: "Check the flow of this text." It works for English, and your text stays on your computer.

## How well it works

**Eyes, compared with 84 real people** (Provo Corpus, half of the texts for fitting, these numbers from the other half):

| | Words skipped | Off per word | Time per word, r |
|---|---|---|---|
| People | 45% | | |
| Old eyes | 32% | 13 points | 0.86 |
| New eyes | 44% | 8 points | 0.87 |

**Flow** (glides or gets stuck, from word length and how common a word is) also fits people: the heavier a sentence by our flow, the slower they read it (r = -0.67, 128 sentences).

**Does the whole reader notice more?** Same content, some sentences rewritten in heavy words, 3 texts:

| Reader | Heavy version loses |
|---|---|
| Before | 2.7 points |
| New eyes only | 1.7 points |
| New eyes + flow (**used now**) | 8.7 points |

With the full reader (five readers, page picture): before -0.1 points, two of three heavy texts even scored higher. Now 7.4 points, all three lower (`full.txt`).

Old damage test: 5.0 points before, 5.6 now, so no real difference.

## Short is not the same as familiar

Uli: people fly over "is", "a", "but", "and", but not over "cpr". The data agrees (`short_words.txt`), for words of 1 to 3 letters:

| | People jump over it | Eyes at first | Eyes now |
|---|---|---|---|
| very familiar | 67% | 69% | 70% |
| familiar | 51% | 60% | 53% |
| unusual (only 5 words) | 32% | 50% | 44% |

Words in capitals (CPR) were ignored as names before; now they count.
The smooth/heavy table above with three readers was made before this change, the full reader after it.

## Which words may be skipped? Lists and literature

Checked with a second study: 14 people reading a whole novel ([GECO](https://expsy.ugent.be/downloads/geco/), 56,000 words). How often words of 3 letters are jumped over there:

| Frequency (Zipf, 7 = "the") | Jumped over | For example |
|---|---|---|
| above 6.5 | 65% | the, and, was |
| 6 to 6.5 | 62% | had, her, out |
| 5 to 6 | 55% | did, say, old |
| 4 to 5 | 54% | tea, sat, arm |
| 3 to 4 ("cpr" is 3.4) | 47% (118 words) | ami, une, wit |
| below 3 | 43% (16 words) | jot, Oho |

So our 44% for "cpr" fits. The 32% above came from five words only.

Lists compared (fit on the novel, tested on the 84 people, `word_lists.txt`): `wordfreq` (used) 0.857, film subtitles ([SUBTLEX-US](https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexus/overview.htm)) 0.853, wordfreq plus how many people know a word ([62,000 words](https://osf.io/g4xrt/)) 0.857. No list beats the one we have. "cpr", "api" and "url" are in neither of the other two.

Literature:
- Word length matters most, then frequency and how predictable a word is: [Brysbaert & Vitu 1998](https://web-archive.southampton.ac.uk/cogprints.org/3422/index.html), [Rayner et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3543826).
- Abbreviations are read differently from words, and capitals warn the eye before it gets there: [Slattery et al. 2011](https://staffprofiles.bournemouth.ac.uk/display/journal-article/197243) (only the abstract was read).

## Weak spots

- What is familiar is the same for every reader: it comes from how common a word is in English. A programmer knows "git" better than that.

- The heavy texts were written by Claude with exactly the kind of words flow looks for. A fresh test with someone else's texts is missing.
- The final variant was picked on the same texts.
- READMEs that never say what they are ("no-what") are noticed less than before: 1.8 instead of 6.7 points. Cause unknown.
- Flow doesn't see long, nested sentences made of short words.
- The 84 people read ordinary texts, not READMEs.

## Files

`test_eyes.py` checks the eyes against the 84 people. `fit.py` (eyes), `flow_vs_people.py`, `run.sh` and `compare.py` (whole reader; the texts and results they need are not in this repo), `words.csv` and `sentences.csv` (people against model). The raw data (70 MB) is at https://osf.io/sjefs/, file `Provo_Corpus-Eyetracking_Data.csv`.

## Is it safe?

- **It reads** only the file you give it.
- **It sends** nothing. Only the first start downloads the word list.
- **It changes** nothing.

On every change, GitHub runs the tests, looks for passwords and keys in all commits, and checks the code for known kinds of security holes. The badges at the top show the result. The [OpenSSF Scorecard](https://scorecard.dev) is an outside check: it rates from 0 to 10 how carefully a project is run. None of this is a guarantee, so feel free to read the code. Found a hole? See [SECURITY.md](SECURITY.md).

## License

[CC BY 4.0](LICENSE): use, change and share it, also commercially, as long as you credit hovercat.

`words.csv` and `sentences.csv` are averages we made from the [Provo Corpus](https://osf.io/sjefs/) by Steven G. Luke and Kiel Christianson, also [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit them for the data.
