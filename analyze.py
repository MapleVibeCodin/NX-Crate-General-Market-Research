"""Summarize the bundled fictional series without network access."""
import csv
from datetime import date
from pathlib import Path
from statistics import median


def summarize(path):
    with path.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    start = min(date.fromisoformat(row["day"]) for row in rows)
    groups = {}
    seen = set()
    for row in rows:
        key = row["series"], row["day"]
        if key in seen:
            raise ValueError(f"Duplicate observation {key}")
        seen.add(key)
        week = (date.fromisoformat(row["day"]) - start).days // 7
        if week > 1:
            raise ValueError("Expected a two-week example")
        weeks = groups.setdefault(row["series"], [[], []])
        if row["median_sale"]:
            weeks[week].append(int(row["median_sale"]))
    for name, (first, second) in groups.items():
        coverage = f"{len(first)}/7 and {len(second)}/7 days"
        if min(len(first), len(second)) < 3 or median(first) <= 0:
            print(name, coverage, "insufficient data")
            continue
        a, b = median(first), median(second)
        print(name, coverage, f"{a:,.0f} -> {b:,.0f} ({b/a-1:+.1%})")


if __name__ == "__main__":
    summarize(Path(__file__).with_name("sample_data.csv"))
