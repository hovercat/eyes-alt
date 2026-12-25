---
name: eyes-alt
description: Shows where a reader's eyes glide through a text and on which words they get stuck, fitted to 84 real people. Use when a text should flow, feel light or be easy to read, when looking for heavy words, or when the user asks about eyes, flow or skipped words. Offline, free, takes a second. For whether a text is clear or boring, use human-reader.
---

1. Run `eyes.py FILE` on the text (Markdown or plain text, English or German).
   `·` is a word the eyes jumped over. Flow goes from -1 (stuck) to 1 (glides).
2. **Fix the heavy lines.** `eyes stuck on` names the words: swap them for short words everybody knows, or split the sentence.
   Keep names and technical terms the reader needs. Never change the meaning for flow.
3. Run it again and show the user the lines before and after.

What it doesn't see: whether the text is true, clear or interesting, and long nested sentences made of short words.
English and German only: how familiar a word is comes from their word frequencies. Only English was compared with real people.

`STUDY.md` has the study behind it. The other files repeat it: `fit.py`, `flow_vs_people.py`, `short_words.py`, `word_lists.py`.
After changing `eyes.py`, copy it to the human-reader skill, which uses the same file.
