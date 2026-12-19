"""ANDONLIFE-6000 temporal baseline - SYNTHETIC data, generator recovery only.

Reproduces the split in benchmark-baseline-results.json:
train months 1-8, test months 11-12 (9-10 held as gap).
Expected (already run, do not treat as target to beat by leakage):
  resolve MAE global median 41.06 / category 36.55 / category x trigger 36.51
  escalation prevalence 0.2974, category-rate AUPRC 0.4137
Usage: python3 andonlife-temporal-baseline.py andonlife6000_events.csv
Dataset DOI 10.5281/zenodo.25312430 (CC BY 4.0 data; MIT script).
Leakage guard: ack_minutes, close_minutes, downtime_minutes, escalated,
escalation_level, final_state are post-detection; excluded as inputs.
Deterministic generator rules (escalated if resolve>120 etc.) must be
disclosed in any write-up; recovering them is not a factory finding.
"""
import csv, statistics, sys
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "andonlife6000_events.csv"
rows = list(csv.DictReader(open(path, newline="")))
train = [r for r in rows if int(r["month"]) <= 8]
test = [r for r in rows if int(r["month"]) >= 11]
print(f"train n={len(train)} test n={len(test)} (synthetic)")

def mae(pred, key="resolve_minutes"):
    return sum(abs(p - float(r[key])) for p, r in zip(pred, test)) / len(test)

global_med = statistics.median(float(r["resolve_minutes"]) for r in train)
by_cat, by_cat_trig = defaultdict(list), defaultdict(list)
for r in train:
    by_cat[r["category"]].append(float(r["resolve_minutes"]))
    by_cat_trig[(r["category"], r["trigger_source"])].append(float(r["resolve_minutes"]))
cat_med = {k: statistics.median(v) for k, v in by_cat.items()}
ct_med = {k: statistics.median(v) for k, v in by_cat_trig.items()}

print("global median MAE", round(mae([global_med] * len(test)), 2))
print("category median MAE", round(mae([cat_med.get(r["category"], global_med) for r in test]), 2))
print("category x trigger MAE", round(mae(
    [ct_med.get((r["category"], r["trigger_source"]), cat_med.get(r["category"], global_med))
     for r in test]), 2))
prev = sum(r["escalated"] in ("True", "true", "1") for r in test) / len(test)
print("test escalation prevalence", round(prev, 4))
print("Label: synthetic generator recovery only, not real-world performance.")
