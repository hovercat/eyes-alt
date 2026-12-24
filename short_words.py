#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas", "numpy", "wordfreq>=3.1"]
# ///
"""Uli: short words are not all flown over, only the familiar ones. What do 84 people do?"""
import math, pathlib, re, sys
import pandas as pd
from wordfreq import zipf_frequency
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eyes import eye_costs
d = pd.read_csv(sys.argv[1], encoding="latin-1", low_memory=False, usecols=["Text_ID", "Word_Number", "Word", "IA_SKIP", "IA_FIRST_RUN_DWELL_TIME", "IA_DWELL_TIME"]).dropna(subset=["Word"])
d["ms"] = d.IA_FIRST_RUN_DWELL_TIME.where(d.IA_SKIP == 0)
w = d.groupby(["Text_ID", "Word_Number"]).agg(word=("Word", "first"), skip=("IA_SKIP", "mean"), ms=("ms", "mean")).reset_index()
w["bare"] = w.word.map(lambda x: re.sub(r"['’]s\b|\W", "", str(x))); w["len"] = w.bare.str.len(); w["zipf"] = w.bare.map(lambda b: zipf_frequency(b, "en"))
w = w[w.len > 0]
w["model"] = [1 / (1 + math.exp(-eye_costs(x)[0])) for x in w.word]; w["model_ms"] = [eye_costs(x)[1] for x in w.word]
for lo, hi in ((1, 3), (4, 5), (6, 8), (9, 30)):
    for zl, zh, name in ((6, 9, "very familiar"), (5, 6, "familiar"), (4, 5, "less"), (0, 4, "unusual")):
        x = w[w.len.between(lo, hi) & (w.zipf >= zl) & (w.zipf < zh)]
        if len(x) > 2: print(f"{lo}-{hi} letters {name:14} n={len(x):4}  people skip {x.skip.mean():4.0%} model {x.model.mean():4.0%}   stop {x.ms.mean():4.0f} ms model {x.model_ms.mean():4.0f}   {', '.join(x.bare.drop_duplicates()[:6])}")
