"""Sample sentences that contain mental-health-related words from two public corpora.

Corpora (NLTK distribution, downloaded by scripts/00_get_corpora.sh):
  - Brown Corpus (American English, published texts, 1961)
  - Reuters-21578 (news wire, 1987)

Output: data/items.csv and potato/data/items.jsonl
Each target word gets the same number of items, split as evenly as possible between corpora.
"""
import csv
import glob
import html
import json
import os
import random
import re

RAW = os.path.join(os.path.dirname(__file__), "..", "raw")
OUT_CSV = os.path.join(os.path.dirname(__file__), "..", "data", "items.csv")
OUT_JSONL = os.path.join(os.path.dirname(__file__), "..", "potato", "data", "items.jsonl")
RETEST_JSONL = os.path.join(os.path.dirname(__file__), "..", "potato_retest", "data", "items.jsonl")
RETEST_PER_TARGET = 5  # 20 items re-annotated later, in a new order, for intra-annotator reliability

TARGETS = ["depressed", "depression", "panic", "anxious"]
PER_TARGET = 15
MIN_WORDS, MAX_WORDS = 8, 40
SEED = 2026


def clean(text):
    text = re.sub(r"\s+([,.;:!?')])", r"\1", text)
    text = re.sub(r"([(`])\s+", r"\1", text)
    text = text.replace("``", '"').replace("''", '"')
    return re.sub(r"\s+", " ", text).strip()


def brown_sentences():
    for path in sorted(glob.glob(os.path.join(RAW, "brown", "c[a-r][0-9][0-9]"))):
        with open(path, encoding="latin-1") as f:
            for line in f:
                line = line.strip()
                if line:
                    words = [w.rsplit("/", 1)[0] for w in line.split()]
                    yield "Brown", os.path.basename(path), clean(" ".join(words))


def reuters_sentences():
    paths = sorted(glob.glob(os.path.join(RAW, "reuters", "training", "*")) +
                   glob.glob(os.path.join(RAW, "reuters", "test", "*")))
    for path in paths:
        with open(path, encoding="latin-1") as f:
            lines = f.read().split("\n")
        # The first line of each Reuters file is the headline (in capitals): skip it.
        body = html.unescape(" ".join(lines[1:]))
        for s in re.split(r"(?<=[.!?])\s+", body):
            yield "Reuters", "/".join(path.split(os.sep)[-2:]), clean(s)


def is_proper_name(sentence, term):
    """True if the word is capitalised somewhere other than the sentence start (e.g. the surname Panic)."""
    for m in re.finditer(r"\b" + term + r"\b", sentence, flags=re.I):
        word = m.group(0)
        before = sentence[:m.start()].strip(' "\'(-')
        after = sentence[m.end():m.end() + 8].lower()
        if word[0].isupper() and (before or re.match(r"\s+(said|also|told|added|has|is)\b", after)):
            return True
    return False


def main():
    rng = random.Random(SEED)
    pools = {t: {"Brown": [], "Reuters": []} for t in TARGETS}
    seen = set()
    for gen in (brown_sentences(), reuters_sentences()):
        for corpus, doc, s in gen:
            n = len(s.split())
            if not (MIN_WORDS <= n <= MAX_WORDS) or s.lower() in seen:
                continue
            if s.isupper():  # Reuters headlines in capitals
                continue
            low = s.lower()
            hits = [t for t in TARGETS if re.search(r"\b" + t + r"\b", low)]
            if len(hits) == 1 and not is_proper_name(s, hits[0]):
                pools[hits[0]][corpus].append((doc, s))
                seen.add(low)

    rows = []
    for t in TARGETS:
        b, r = pools[t]["Brown"], pools[t]["Reuters"]
        rng.shuffle(b)
        rng.shuffle(r)
        half = PER_TARGET // 2
        take_b = min(len(b), PER_TARGET - min(len(r), half))
        take_r = PER_TARGET - take_b
        chosen = [("Brown", d, s) for d, s in b[:take_b]] + [("Reuters", d, s) for d, s in r[:take_r]]
        rng.shuffle(chosen)
        for corpus, doc, s in chosen:
            rows.append({"term": t, "corpus": corpus, "doc": doc, "text": s})

    rng.shuffle(rows)
    for i, row in enumerate(rows, 1):
        row["id"] = f"item_{i:03d}"

    os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
    os.makedirs(os.path.dirname(OUT_JSONL), exist_ok=True)
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "term", "corpus", "doc", "text"])
        w.writeheader()
        w.writerows(rows)
    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for row in rows:
            # Bold the target word so annotators know which word to judge.
            shown = re.sub(r"\b(" + row["term"] + r")\b", r"<b>\1</b>", row["text"], count=1, flags=re.I)
            f.write(json.dumps({"id": row["id"], "text": shown}) + "\n")

    # Re-test set: 5 items per target word, new random order.
    retest = []
    for t in TARGETS:
        retest += rng.sample([r for r in rows if r["term"] == t], RETEST_PER_TARGET)
    rng.shuffle(retest)
    os.makedirs(os.path.dirname(RETEST_JSONL), exist_ok=True)
    with open(RETEST_JSONL, "w", encoding="utf-8") as f:
        for row in retest:
            shown = re.sub(r"\b(" + row["term"] + r")\b", r"<b>\1</b>", row["text"], count=1, flags=re.I)
            f.write(json.dumps({"id": row["id"], "text": shown}) + "\n")
    print(f"re-test items: {len(retest)}")

    for t in TARGETS:
        n_b = sum(1 for r in rows if r["term"] == t and r["corpus"] == "Brown")
        n_r = sum(1 for r in rows if r["term"] == t and r["corpus"] == "Reuters")
        print(f"{t:12s} Brown {n_b:2d}  Reuters {n_r:2d}  (pool: {len(pools[t]['Brown'])} / {len(pools[t]['Reuters'])})")
    print(f"total items: {len(rows)}")


if __name__ == "__main__":
    main()
