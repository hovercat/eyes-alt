#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["polars", "fastexcel", "numpy", "scikit-learn", "wordfreq>=3.1", "pandas", "pyarrow"]
# ///
"""Which word list tells best what people jump over? Fit on a novel (GECO, 14 people), test on Provo (84 people).
Usage: word_lists.py geco.parquet provo.csv prevalence.xlsx subtlex.txt"""
import re, sys, warnings
import numpy as np, pandas as pd, polars as pl
from sklearn.linear_model import LogisticRegression
from wordfreq import zipf_frequency
warnings.filterwarnings("ignore")
geco, provo, prev, sub = sys.argv[1:]
bare = lambda w: re.sub(r"['’]s\b|\W", "", str(w))
prev = pl.read_excel(prev).to_pandas(); print("prevalence columns:", list(prev.columns)[:8], len(prev))
word_col, known_col = prev.columns[0], next(c for c in prev.columns if "know" in c.lower())
KNOWN = {str(w).lower(): float(k) for w, k in zip(prev[word_col], prev[known_col])}
s = pd.read_csv(sub, sep="\t", encoding="latin-1"); print("subtlex columns:", list(s.columns))
CD = {str(w).lower(): c for w, c in zip(s.Word, s.SUBTLCD)}; WF = {str(w).lower(): c for w, c in zip(s.Word, s.SUBTLWF)}
g = pl.read_parquet(geco, columns=["PP_NR", "WORD_ID", "WORD", "WORD_SKIP"]).to_pandas()
g = g[g.WORD.notna()]; g["skip"] = pd.to_numeric(g.WORD_SKIP, errors="coerce")
g = g.groupby("WORD_ID").agg(word=("WORD", "first"), skip=("skip", "mean"), n=("skip", "size")).reset_index()
p = pd.read_csv(provo, encoding="latin-1", low_memory=False, usecols=["Text_ID", "Word_Number", "Word", "IA_SKIP"]).dropna(subset=["Word"])
p = p.groupby(["Text_ID", "Word_Number"]).agg(word=("Word", "first"), skip=("IA_SKIP", "mean"), n=("IA_SKIP", "size")).reset_index()
for d in (g, p):
    d["bare"] = d.word.map(bare); d["length"] = d.bare.str.len(); low = d.bare.str.lower()
    d["wordfreq"] = low.map(lambda w: zipf_frequency(w, "en") if w else 7)
    d["subtlex"] = low.map(lambda w: np.log10(WF.get(w, 0.01)) + 3)
    d["films"] = low.map(lambda w: np.log10(CD.get(w, 0.01) + 0.01))  # share of films that use the word
    d["known"] = low.map(KNOWN); d["listed"] = d.known.notna(); d["known"] = d.known.fillna(1.0)
    d["length2"] = np.sqrt(d.length.clip(lower=1)); d["top"] = ((d.length <= 3) & (d.wordfreq >= 6)).astype(int)
g, p = g[g.length.between(1, 25) & g.skip.notna()], p[p.length.between(1, 25)]
print(f"\nGECO: {len(g)} words, skipped {g.skip.mean():.0%}. Provo: {len(p)} words, skipped {p.skip.mean():.0%}. In the 'known' list: {p.listed.mean():.0%} of Provo words\n")
def fit(cols):
    X = pd.concat([g[cols], g[cols]]); y = np.r_[np.ones(len(g)), np.zeros(len(g))]; w = np.r_[g.skip * g.n, (1 - g.skip) * g.n]
    return LogisticRegression(C=1e6, max_iter=3000).fit(X, y, sample_weight=w)
print(f"{'uses':42}{'r on Provo':>11}{'r, up to 4 letters':>20}")
for name, cols in {"length": ["length"], "length + wordfreq": ["length", "wordfreq"], "  + bonus for is, a, and (used now)": ["length", "wordfreq", "top"], "length + subtlex": ["length", "subtlex"],
                   "length + films": ["length", "films"], "length + wordfreq + known": ["length", "wordfreq", "known"], "length + wordfreq + films + known": ["length", "wordfreq", "films", "known"],
                   "sqrt length + wordfreq": ["length", "length2", "wordfreq"]}.items():
    q = fit(cols).predict_proba(p[cols])[:, 1]; k = p.length <= 4
    print(f"{name:42}{np.corrcoef(q, p.skip)[0,1]:11.3f}{np.corrcoef(q[k], p.skip[k])[0,1]:20.3f}")
print("\nShort words, both studies: how often jumped over")
both = pd.concat([g.assign(study="novel"), p.assign(study="texts")])
for lo, hi in ((1, 2), (3, 3), (4, 4)):
    for zl, zh in ((6.5, 9), (6, 6.5), (5, 6), (4, 5), (3, 4), (0, 3)):
        out = []
        for st in ("novel", "texts"):
            x = both[(both.study == st) & both.length.between(lo, hi) & (both.wordfreq >= zl) & (both.wordfreq < zh)]
            out.append(f"{st} {x.skip.mean():4.0%} (n={len(x):5})" if len(x) > 4 else f"{st}    - (n={len(x):5})")
        ex = both[both.length.between(lo, hi) & (both.wordfreq >= zl) & (both.wordfreq < zh)].bare.value_counts().index[:7]
        print(f"{lo}-{hi} letters, frequency {zl}-{zh}: {'  '.join(out)}  {', '.join(ex)}")
caps = g[g.bare.str.fullmatch(r"[A-Z]{2,5}")]; print("\ncapitals in the novel:", len(caps), f"{caps.skip.mean():.0%}", caps.bare.value_counts().index[:12].tolist())
for w in ("cpr", "git", "api", "url", "sun", "nor"): print(w, "wordfreq", zipf_frequency(w, "en"), "films %", CD.get(w), "known by", KNOWN.get(w))
