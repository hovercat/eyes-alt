#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "pandas", "scikit-learn", "wordfreq>=3.1"]
# ///
"""Compare the reader's eyes with 84 real people (Provo Corpus, https://osf.io/sjefs/).

Fit on odd texts, judge on even ones. Usage: fit.py Provo_Corpus-Eyetracking_Data.csv
"""
import math, random, re, sys
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from wordfreq import zipf_frequency

raw = pd.read_csv(sys.argv[1], encoding="latin-1", low_memory=False,
                  usecols=["Participant_ID", "Text_ID", "Word_Number", "Word", "IA_SKIP", "IA_FIRST_RUN_DWELL_TIME", "IA_FIRST_RUN_FIXATION_COUNT", "IA_REGRESSION_IN"])
raw = raw.dropna(subset=["Word", "Text_ID", "Word_Number"])
words = raw.drop_duplicates(["Text_ID", "Word_Number"]).sort_values(["Text_ID", "Word_Number"])[["Text_ID", "Word_Number", "Word"]].copy()
words["bare"] = words.Word.map(lambda w: re.sub(r"\W", "", str(w)))
words["length"] = words.bare.str.len()
words["zipf"] = words.bare.map(lambda w: zipf_frequency(w, "en") if w else 7)
words["stop"] = words.Word.astype(str).str.contains(r"[.,;:!?]").astype(int)
g = words.groupby("Text_ID")
words["seen"] = [int(b.lower() in set(x.lower() for x in words.bare[(words.Text_ID == t) & (words.Word_Number < n)]) and l > 3)
                 for t, n, b, l in zip(words.Text_ID, words.Word_Number, words.bare, words.length)]
words["prev_length"] = g.length.shift(1).fillna(5)
words["prev_stop"] = g.stop.shift(1).fillna(1)
data = raw.drop(columns="Word").merge(words, on=["Text_ID", "Word_Number"]).sort_values(["Participant_ID", "Text_ID", "Word_Number"])
data["prev_skipped"] = data.groupby(["Participant_ID", "Text_ID"]).IA_SKIP.shift(1).fillna(0)
# "short" = short and very familiar (is, a, but, and). Uli: "cpr" is short too, but nobody flies over it.
for t in (data, words):
    t["short"] = ((t.length <= 3) & (t.zipf >= 6)).astype(int)  # length x familiarity was no better
data["prev_skipped_length"] = data.prev_skipped * data.prev_length

# Tried and dropped, they changed nothing: word already seen in the text, punctuation before or after.
SKIP = ["length", "short", "zipf", "prev_skipped", "prev_skipped_length"]
TIME = ["length", "zipf"]
train, test = data[data.Text_ID % 2 == 1], words[words.Text_ID % 2 == 0]
skip = LogisticRegression(C=1e6, max_iter=2000).fit(train[SKIP], train.IA_SKIP)
fixed = train[(train.IA_SKIP == 0) & train.IA_FIRST_RUN_DWELL_TIME.between(50, 1500)]
time = LinearRegression().fit(fixed[TIME], fixed.IA_FIRST_RUN_DWELL_TIME)
print("skip:", round(skip.intercept_[0], 3), dict(zip(SKIP, skip.coef_[0].round(3))))
print("time:", round(time.intercept_, 1), dict(zip(TIME, time.coef_.round(1))))

def old(w, prev_skipped):
    return 0.9 * math.exp(-0.22 * w.length) * w.zipf / 7, 170 + 15 * (7 - w.zipf) + 12 * max(0, w.length - 6)

S, T = dict(zip(SKIP, skip.coef_[0])), dict(zip(TIME, time.coef_))
def new(w, prev_skipped):
    x = skip.intercept_[0] + sum(S[k] * getattr(w, k) for k in ("length", "short", "zipf")) + prev_skipped * (S["prev_skipped"] + S["prev_skipped_length"] * w.prev_length)
    return 1 / (1 + math.exp(-x)), time.intercept_ + sum(T[k] * getattr(w, k) for k in TIME)

people = data[data.Text_ID % 2 == 0]
human = people.groupby(["Text_ID", "Word_Number"]).agg(skip=("IA_SKIP", "mean"), ms=("IA_FIRST_RUN_DWELL_TIME", lambda s: s.fillna(0).sum() / len(s))).reset_index()
a = people[people.Participant_ID.str[-2:].astype(int) % 2 == 0].groupby(["Text_ID", "Word_Number"]).IA_SKIP.mean()
b = people[people.Participant_ID.str[-2:].astype(int) % 2 == 1].groupby(["Text_ID", "Word_Number"]).IA_SKIP.mean()
runs = people.groupby(["Participant_ID", "Text_ID"]).IA_SKIP.apply(lambda s: ((s == 1) & (s.shift(1) == 1)).mean()).mean()

def simulate(eyes, readers=200):
    rows = {}
    double = total = 0
    for r in range(readers):
        rng, prev, text = random.Random(r), 0, None
        for w in test.itertuples():
            if w.Text_ID != text: prev, text = 0, w.Text_ID
            p, ms = eyes(w, prev)
            s = int(rng.random() < p)
            double += s and prev; total += 1
            k = rows.setdefault((w.Text_ID, w.Word_Number), [0, 0.0]); k[0] += s; k[1] += 0 if s else ms
            prev = s
    out = pd.DataFrame([(t, n, s / readers, ms / readers) for (t, n), (s, ms) in rows.items()], columns=["Text_ID", "Word_Number", "skip", "ms"])
    return out, double / total

print(f"\n{'on unseen texts':22}{'skipped':>9}{'2 in a row':>12}{'ms/word':>9}{'r(skip)':>9}{'r(time)':>9}{'skip off by':>13}")
print(f"{'84 people':22}{human.skip.mean():9.0%}{runs:12.0%}{human.ms.mean():9.0f}{np.corrcoef(a, b)[0,1]:9.2f}")
table = human.merge(test[["Text_ID", "Word_Number", "Word"]])
for name, eyes in (("old eyes", old), ("new eyes", new)):
    sim, double = simulate(eyes)
    m = human.merge(sim, on=["Text_ID", "Word_Number"], suffixes=("", "_sim"))
    print(f"{name:22}{m.skip_sim.mean():9.0%}{double:12.0%}{m.ms_sim.mean():9.0f}{np.corrcoef(m.skip, m.skip_sim)[0,1]:9.2f}{np.corrcoef(m.ms, m.ms_sim)[0,1]:9.2f}{(m.skip - m.skip_sim).abs().mean():13.0%}")
    table[name.split()[0] + "_skip"] = m.skip_sim.round(3); table[name.split()[0] + "_ms"] = m.ms_sim.round(0)
table.round(3).to_csv("words.csv", index=False)
