"""Label the same items with a large language model, using the same codebook as the human annotator.

Two ways to run it:
  1. With an API key: set ANTHROPIC_API_KEY (pip install anthropic) and run
         python scripts/03_llm_labels.py --model <model-name>
     Every prompt and raw answer is saved to labels/llm_raw.jsonl so the run can be audited.
  2. Without a key: run with --print-prompt, paste the prompt into a chat assistant,
     and save its answer as labels/llm.csv (columns: id, sense).
  For the codebook v2 round: --terms anxious panic --out llm_v2.csv

The prompt is the codebook plus the numbered sentences, and asks for one label per item.
"""
import argparse
import csv
import json
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..")
LABELS = ["CLINICAL", "EVERYDAY", "NONEMOTIONAL", "UNCLEAR"]


def build_prompt(terms=None):
    codebook = open(os.path.join(ROOT, "codebook.md"), encoding="utf-8").read()
    items = list(csv.DictReader(open(os.path.join(ROOT, "data", "items.csv"), encoding="utf-8")))
    if terms:
        items = [r for r in items if r["term"] in terms]
    lines = [f'{r["id"]}\tTarget word: {r["term"]}\tSentence: {r["text"]}' for r in items]
    return (
        "You are annotating sentences for a linguistics study. Follow this codebook exactly.\n\n"
        + codebook
        + "\n\nFor each item below, give exactly one label from: " + ", ".join(LABELS) + ".\n"
        "Answer only with CSV lines in the form: id,label (no header, no explanations).\n\n"
        + "\n".join(lines)
    )


def parse_answer(text):
    rows = []
    for m in re.finditer(r"(item_\d{3})\s*,\s*([A-Z\-]+)", text):
        label = m.group(2).replace("-", "")
        if label in LABELS:
            rows.append({"id": m.group(1), "sense": label})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=None, help="model name for the API run")
    ap.add_argument("--print-prompt", action="store_true")
    ap.add_argument("--terms", nargs="*", help="only these target words, e.g. --terms anxious panic")
    ap.add_argument("--out", default="llm.csv", help="file name inside labels/")
    args = ap.parse_args()
    prompt = build_prompt(args.terms)
    if args.print_prompt or not os.environ.get("ANTHROPIC_API_KEY"):
        print(prompt)
        return
    import anthropic  # only needed for the API route
    client = anthropic.Anthropic()
    msg = client.messages.create(model=args.model, max_tokens=4000, temperature=0,
                                 messages=[{"role": "user", "content": prompt}])
    answer = "".join(block.text for block in msg.content if block.type == "text")
    os.makedirs(os.path.join(ROOT, "labels"), exist_ok=True)
    with open(os.path.join(ROOT, "labels", "llm_raw.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"model": args.model, "prompt": prompt, "answer": answer}) + "\n")
    rows = parse_answer(answer)
    with open(os.path.join(ROOT, "labels", args.out), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "sense"])
        w.writeheader()
        w.writerows(rows)
    print(f"saved {len(rows)} LLM labels")


if __name__ == "__main__":
    main()
