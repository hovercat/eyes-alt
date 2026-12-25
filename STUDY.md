# The study behind eyes-alt

How well the simulated eyes match real people, and where they are wrong. For what eyes-alt does and how to install it, see the [README](README.md).

## Compared with 84 real people

The Provo Corpus recorded the eyes of 84 people reading English texts. Half of the texts were used to build eyes-alt. These numbers are from the other half:

| | People | eyes-alt |
|---|---|---|
| Words jumped over | 45% | 44% |

- For a single word, eyes-alt is off by 8 percentage points on average.
- How long the eyes stay on a word fits with r = 0.87 (1 is perfect).
- The heavier eyes-alt finds a sentence, the slower people read it: r = -0.67 over 128 sentences. "Heavy" comes from how long and how rare the words are.

## Short is not the same as familiar

People jump over "is", "a", "but" and "and", but less often over a rare short word like "cpr". For words of 1 to 3 letters (`short_words.txt`):

| | People jump over it | eyes-alt |
|---|---|---|
| very familiar | 67% | 70% |
| familiar | 51% | 53% |
| unusual (only 5 words) | 32% | 44% |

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

So 44% for rare short words fits. The 32% above came from five words only.

Lists compared (fit on the novel, tested on the 84 people, `word_lists.txt`): `wordfreq` (used) 0.857, film subtitles ([SUBTLEX-US](https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexus/overview.htm)) 0.853, wordfreq plus how many people know a word ([62,000 words](https://osf.io/g4xrt/)) 0.857. No list beats the one we have. "cpr", "api" and "url" are in neither of the other two.

Literature:
- Word length matters most, then frequency and how predictable a word is: [Brysbaert & Vitu 1998](https://web-archive.southampton.ac.uk/cogprints.org/3422/index.html), [Rayner et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3543826).
- Abbreviations are read differently from words, and capitals warn the eye before it gets there: [Slattery et al. 2011](https://staffprofiles.bournemouth.ac.uk/display/journal-article/197243) (only the abstract was read).

## Does it help to judge a text?

[reply-alt](https://github.com/hovercat/reply-alt) is a simulated reader that rates texts from 0 to 100, and it uses these eyes. We gave it three READMEs, each also in a version with the same content but heavy words. Its rating should be lower for the heavy ones:

| reply-alt | Heavy version loses |
|---|---|
| without eyes-alt | -0.1 points (so no loss) |
| with eyes-alt | 7.4 points |

With eyes-alt, all three heavy versions were rated lower (`full.txt`).

## Weak spots

- What is familiar is the same for every reader: it comes from how common a word is in English. A programmer knows "git" better than that.
- The heavy texts were written by Claude, with exactly the kind of words eyes-alt looks for. A test with someone else's texts is missing.
- The version of eyes-alt that did best on these three texts was kept, so the result may look a little too good.
- With eyes-alt, reply-alt is worse at noticing READMEs that never say what they are: they lose 1.8 points instead of 6.7. Cause unknown.
- German texts use a German word list, but the rest was built from people reading English. German words are longer, so German may look a bit too heavy.
- Long, nested sentences made of short words are not noticed.
- The 84 people read ordinary texts, not READMEs.

## Files

- `test_eyes.py` checks eyes-alt against the 84 people. GitHub runs it on every change.
- `fit.py`, `flow_vs_people.py`, `short_words.py` and `word_lists.py` made the numbers above. They need the raw data (70 MB): `Provo_Corpus-Eyetracking_Data.csv` from https://osf.io/sjefs/. `word_lists.py` also needs the novel and the word lists linked above.
- `words.csv` and `sentences.csv` compare people and eyes-alt, word by word and sentence by sentence.
- `run.sh` and `compare.py` made the test with reply-alt. The texts and results they need are not in this repo.
