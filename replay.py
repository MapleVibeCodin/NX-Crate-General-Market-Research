"""Replay top-five results using only the published equipment table."""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import median

groups = defaultdict(list)
with Path(__file__).with_name("equipment.csv").open(encoding="utf8") as source:
    for row in csv.DictReader(source):
        groups[row["crate"]].append(row)

def rank(rows, key, value):
    values = [float(r[key]) for r in rows]
    return sum((x < value) + 0.5 * (x == value) for x in values)

for crate, rows in groups.items():
    known = [r for r in rows if r["return_pct"]]
    if not known:
        print(crate, len(rows), "ungraded")
        continue
    winners = sorted(known, key=lambda r: -float(r["return_pct"]))[:5]
    def divergence(r):
        return (rank(rows, "momentum_pct", float(r["momentum_pct"]))
                - rank(rows, "trade_change_pct", float(r["trade_change_pct"])))
    def hits(score):
        picks = sorted(rows, key=score, reverse=True)[:5]
        return sum(r in winners for r in picks)
    print(crate, rows[0]["retirement"], len(known), len(rows),
          "median %", round(median(float(r["return_pct"]) for r in known), 2),
          "volume", hits(lambda r: float(r["mean_trades"])),
          "divergence", hits(divergence))
    cheap = sorted(rows, key=lambda r: float(r["entry_nx"]))[:len(rows)//4]
    for label, subset in [("low", cheap), ("rest", [r for r in rows if r not in cheap])]:
        returns = [float(r["return_pct"]) for r in subset if r in known]
        print(label, len(returns), "/", len(subset), "median %", round(median(returns), 2))
