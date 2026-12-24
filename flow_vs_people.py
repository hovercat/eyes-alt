#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas", "scipy", "wordfreq>=3.1"]
# ///
"""Do sentences without flow also slow down real people? Usage: flow_vs_people.py Provo_Corpus-Eyetracking_Data.csv"""
import pathlib, sys
import pandas as pd
from scipy.stats import spearmanr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eyes import Bit, flow
d = pd.read_csv(sys.argv[1], encoding="latin-1", low_memory=False, usecols=["Text_ID", "Sentence_Number", "Word_Number", "Word", "IA_DWELL_TIME", "IA_REGRESSION_OUT", "IA_SKIP"]).dropna(subset=["Word", "Sentence_Number"])
w = d.groupby(["Text_ID", "Sentence_Number", "Word_Number"]).agg(word=("Word", "first"), ms=("IA_DWELL_TIME", "mean"), back=("IA_REGRESSION_OUT", "mean"), skip=("IA_SKIP", "mean")).reset_index()
s = w.groupby(["Text_ID", "Sentence_Number"]).agg(text=("word", " ".join), ms=("ms", "mean"), back=("back", "mean"), skip=("skip", "mean"), n=("word", "size")).reset_index()
s = s[s.n >= 6]
s["flow"] = [flow(Bit(1, "text", t))[0] for t in s.text]
print(len(s), "sentences")
for name, col in (("time per word", "ms"), ("words skipped", "skip"), ("eyes jump back", "back")):
    r, p = spearmanr(s.flow, s[col]); print(f"flow and {name}: r = {r:+.2f} (p = {p:.2g})")
t = s.sort_values("flow"); q = len(t) // 4
print(f"slowest quarter by flow: {t.ms[:q].mean():.0f} ms per word, best quarter: {t.ms[-q:].mean():.0f} ms")
s.round(3).to_csv("sentences.csv", index=False)
