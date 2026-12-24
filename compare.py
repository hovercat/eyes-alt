#!/usr/bin/env python3
"""Does the reader notice heavy writing and damage better? Before, new eyes only, new eyes with flow."""
import collections, difflib, json, pathlib, statistics as st
ROOT = pathlib.Path(__file__).resolve().parent
runs = collections.defaultdict(list)
for path in sorted((ROOT / "runs").glob("*.json")):
    text, config, _ = path.stem.rsplit("--", 2)
    runs[config, text].append(json.loads(path.read_text()))
score = lambda c, t: [100 * r["average"]["success"] for r in runs[c, t]]
def lines(c, t, keep):
    """interest, clear and energy on the chosen sentences only"""
    out = collections.defaultdict(list)
    for r in runs[c, t]:
        for b in r["bits"]:
            if b["text"] in keep:
                for x in b["reactions"].values():
                    out["interest"].append(x["interest"]); out["clear"].append(100 * x["clear"])
    return {k: st.mean(v) for k, v in out.items()}
pairs = sorted({t.rsplit("--", 1)[0] for _, t in runs if "--" in t})
damaged = sorted({t for _, t in runs if "--" not in t} - {"original"})
print("HEAVY WRITING, same content. How much lower is the heavy version?")
print(f"{'':10}{'text':12}{'would install':>22}{'interest*':>18}{'clear*':>18}")
for c in ("before", "eyes", "flow", "heavyonly"):
    drops = []
    for p in pairs:
        s, h = f"{p}--smooth", f"{p}--heavy"
        st_, ht = ([b["text"] for b in runs[c, t][0]["bits"]] for t in (s, h))
        ls, lh = lines(c, s, set(st_) - set(ht)), lines(c, h, set(ht) - set(st_))
        a, b = st.mean(score(c, s)), st.mean(score(c, h))
        drops.append((a - b, ls["interest"] - lh["interest"], ls["clear"] - lh["clear"]))
        print(f"{c:10}{p:12}{a:9.0f} ->{b:4.0f} {a-b:+5.1f}{ls['interest']:8.2f} ->{lh['interest']:5.2f}{ls['clear']:9.0f} ->{lh['clear']:4.0f}")
    print(f"{c:10}{'AVERAGE DROP':12}{st.mean(d[0] for d in drops):21.1f}{st.mean(d[1] for d in drops):17.2f}{st.mean(d[2] for d in drops):17.0f}\n")
print("* only the rewritten sentences\n\nOLD DAMAGE TEST: points lost against the original")
print(f"{'':10}{'original':>9}" + "".join(f"{t[:12]:>14}" for t in damaged) + f"{'mean':>7}")
for c in ("before", "eyes", "flow", "heavyonly"):
    o = st.mean(score(c, "original")); d = [o - st.mean(score(c, t)) for t in damaged]
    print(f"{c:10}{o:9.0f}" + "".join(f"{x:14.1f}" for x in d) + f"{st.mean(d):7.1f}")
print("\nnoise: scores of the same text differ by", {c: round(st.mean(max(v) - min(v) for (k, t) in runs if k == c for v in [score(k, t)]), 1) for c in ("before", "eyes", "flow", "heavyonly")}, "points")
