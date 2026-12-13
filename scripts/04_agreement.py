"""Compute agreement and write results/report.md.

  1. Intra-annotator reliability: the same person's first labels vs. re-test labels (20 items).
  2. Human vs. LLM agreement on all items.
For each comparison: raw agreement, Cohen's kappa, Krippendorff's alpha (nominal),
a confusion table, agreement per target word, and the list of disagreements.

Usage: python scripts/04_agreement.py --human labels/potato__jing.csv \
           --retest labels/potato_retest__jing.csv --llm labels/llm.csv
v2 round: add --human-v2 labels/potato_v2__jing.csv --llm-v2 labels/llm_v2.csv
          (writes results/report_v2.md)
"""
import argparse
import csv
import os
from collections import Counter, defaultdict

import krippendorff
import numpy as np

ROOT = os.path.join(os.path.dirname(__file__), "..")
LABELS = ["CLINICAL", "EVERYDAY", "NONEMOTIONAL", "UNCLEAR"]


def read_labels(path):
    return {r["id"]: r["sense"] for r in csv.DictReader(open(path, encoding="utf-8")) if r["sense"]}


def cohen_kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[l] * cb[l] for l in set(a) | set(b)) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def kripp_alpha(a, b):
    code = {l: i for i, l in enumerate(LABELS)}
    data = np.array([[code[x] for x in a], [code[y] for y in b]], dtype=float)
    if len(set(a) | set(b)) < 2:
        return float("nan")
    return krippendorff.alpha(reliability_data=data, level_of_measurement="nominal")


def compare(name, x, y, items, label_x, label_y):
    ids = [i for i in items if i in x and i in y]
    a, b = [x[i] for i in ids], [y[i] for i in ids]
    out = [f"## {name}", ""]
    out.append(f"Items compared: {len(ids)}")
    out.append(f"Raw agreement: {sum(p == q for p, q in zip(a, b)) / len(ids):.0%}")
    out.append(f"Cohen's kappa: {cohen_kappa(a, b):.2f}")
    out.append(f"Krippendorff's alpha (nominal): {kripp_alpha(a, b):.2f}")
    out.append("")
    out.append(f"Confusion table (rows: {label_x}, columns: {label_y})")
    out.append("")
    out.append("| | " + " | ".join(LABELS) + " |")
    out.append("|---|" + "---|" * len(LABELS))
    for la in LABELS:
        cells = [str(sum(1 for p, q in zip(a, b) if p == la and q == lb)) for lb in LABELS]
        out.append(f"| {la} | " + " | ".join(cells) + " |")
    out.append("")
    by_term = defaultdict(list)
    for i in ids:
        by_term[items[i]["term"]].append(x[i] == y[i])
    out.append("Agreement by target word: " + ", ".join(
        f"{t} {sum(v) / len(v):.0%} (n={len(v)})" for t, v in sorted(by_term.items())))
    out.append("")
    dis = [i for i in ids if x[i] != y[i]]
    out.append(f"Disagreements ({len(dis)}):")
    out.append("")
    for i in dis:
        out.append(f"- {i} [{items[i]['term']}] {label_x}={x[i]}, {label_y}={y[i]}: {items[i]['text']}")
    out.append("")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--human", required=True)
    ap.add_argument("--retest")
    ap.add_argument("--llm")
    ap.add_argument("--human-v2", help="human labels under codebook v2 (anxious + panic items)")
    ap.add_argument("--llm-v2", help="LLM labels under codebook v2")
    args = ap.parse_args()
    items = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "data", "items.csv"), encoding="utf-8"))}
    human = read_labels(args.human)
    report = ["# Results", ""]
    dist = Counter(human.values())
    report.append("Human label distribution: " + ", ".join(f"{l} {dist[l]}" for l in LABELS))
    report.append("")
    if args.retest:
        report += compare("Intra-annotator reliability (first pass vs. re-test)",
                          human, read_labels(args.retest), items, "first", "retest")
    if args.llm:
        report += compare("Human vs. LLM agreement", human, read_labels(args.llm), items, "human", "LLM")
    if args.human_v2:
        v2 = read_labels(args.human_v2)
        sub = {i: r for i, r in items.items() if i in v2}
        report += ["# Codebook v2 round (anxious and panic items only)", ""]
        if args.llm:
            report += compare("Baseline: human vs. LLM under v1, same items",
                              human, read_labels(args.llm), sub, "human_v1", "LLM_v1")
        if args.llm_v2:
            report += compare("Human vs. LLM under v2", v2, read_labels(args.llm_v2), sub, "human_v2", "LLM_v2")
        report += compare("Human v1 vs. human v2 (which labels changed)", human, v2, sub, "v1", "v2")
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    path = os.path.join(ROOT, "results", "report_v2.md" if args.human_v2 else "report.md")
    open(path, "w", encoding="utf-8").write("\n".join(report))
    print("\n".join(report))


if __name__ == "__main__":
    main()
