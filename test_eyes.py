#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["wordfreq>=3.1"]
# ///
"""Do the eyes still move like the 84 real people in words.csv, and still notice heavy words?"""

import csv
import math
import pathlib
import statistics

from eyes import eye_costs, eye_trouble, flow, split_bits


def test_like_real_people():
    rows = list(csv.DictReader((pathlib.Path(__file__).parent / "words.csv").open()))
    costs = [eye_costs(row["Word"]) for row in rows]
    skips = [1 / (1 + math.exp(-odds)) for odds, _ in costs]
    r = statistics.correlation(skips, [float(row["skip"]) for row in rows])
    print(f"{len(rows)} words, jumped over like people: r = {r:.2f}")
    assert r > 0.8


def test_short_is_not_familiar():
    assert eye_costs("and")[0] > eye_costs("cpr")[0]


def test_heavy_words_stop_the_eyes():
    [easy] = split_bits("The cat sat on the mat and it was warm.")
    [heavy] = split_bits("Multifaceted organizational interoperability necessitates harmonization.")
    assert flow(easy)[0] > 0 and not eye_trouble(easy)
    assert flow(heavy)[0] < 0 and "Multifaceted" in eye_trouble(heavy)[0]


def test_german_words_are_known():
    [easy] = split_bits("Die Katze sitzt auf dem Tisch und schaut aus dem Fenster.")
    [heavy] = split_bits("Verwaltungsrechtliche Zuständigkeitsregelungen erfordern Harmonisierungsbestrebungen.")
    assert easy.language == heavy.language == "de"
    assert flow(easy)[0] > 0 and not eye_trouble(easy)
    assert flow(heavy)[0] < flow(easy)[0] and eye_trouble(heavy)


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print("ok:", name)
