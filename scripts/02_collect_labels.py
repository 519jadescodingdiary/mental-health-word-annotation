"""Turn Potato's annotation logs into one tidy CSV per annotator.

Reads every annotation_output/<user>/annotation_history.jsonl in potato/, potato_retest/ and potato_v2/
and keeps the LAST label each user gave each item (so changed answers count once).

Output: labels/<project>__<user>.csv with columns id, sense, confidence
"""
import csv
import glob
import json
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT_DIR = os.path.join(ROOT, "labels")


def collect(project):
    pattern = os.path.join(ROOT, project, "annotation_output", "*", "annotation_history.jsonl")
    for path in sorted(glob.glob(pattern)):
        user = os.path.basename(os.path.dirname(path))
        latest = {}  # (item, schema) -> label
        with open(path, encoding="utf-8") as f:
            for line in f:
                ev = json.loads(line)
                key = (ev["instance_id"], ev["schema_name"])
                if ev["action_type"] == "add_label":
                    latest[key] = ev["new_value"]
                elif ev["action_type"] in ("remove_label", "delete_label"):
                    latest.pop(key, None)
        items = sorted({item for item, _ in latest})
        rows = [{"id": i,
                 "sense": latest.get((i, "sense"), ""),
                 "confidence": latest.get((i, "confidence"), "")} for i in items]
        rows = [r for r in rows if r["sense"]]
        os.makedirs(OUT_DIR, exist_ok=True)
        out = os.path.join(OUT_DIR, f"{project}__{user}.csv")
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "sense", "confidence"])
            w.writeheader()
            w.writerows(rows)
        print(f"{out}: {len(rows)} labelled items")


if __name__ == "__main__":
    for project in ("potato", "potato_retest", "potato_v2"):
        collect(project)
