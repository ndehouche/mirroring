#!/usr/bin/env python3
"""Recreate item_response_frequencies.csv from responses_quantitative_deidentified.csv."""
import csv
from collections import Counter
from pathlib import Path
base = Path(__file__).resolve().parents[1]
with (base / "data" / "responses_quantitative_deidentified.csv").open(newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
output = []
for condition in ("Mirroring", "No mirroring"):
    subset = [r for r in rows if r["condition"] == condition]
    for q in range(5, 16):
        vals = [r[f"Q{q}"] for r in subset if r[f"Q{q}"].strip()]
        counts = Counter(vals)
        denom = len(vals)
        for response, count in sorted(counts.items()):
            output.append({"condition": condition, "question": f"Q{q}", "response_as_recorded": response, "count": count, "nonmissing_n": denom, "percent_of_nonmissing": f"{100*count/denom:.2f}" if denom else ""})
with (base / "data" / "item_response_frequencies_reproduced.csv").open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["condition", "question", "response_as_recorded", "count", "nonmissing_n", "percent_of_nonmissing"])
    writer.writeheader()
    writer.writerows(output)
print("Wrote data/item_response_frequencies_reproduced.csv")
