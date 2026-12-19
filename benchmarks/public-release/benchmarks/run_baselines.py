"""Reproduce the seeded self baselines (A1, A2, S1, S2).

Synthetic benchmark - generator/rubric recovery only, not real-world
performance. Standard library only.

Usage:
  python3 run_baselines.py ANDONLIFE_CSV SYNDEPLOY_CSV [--out results.json]

Dataset version DOIs: ANDONLIFE-6000 10.5281/zenodo.25312430,
SYNDEPLOY-240 10.5281/zenodo.23648012. Expected output matches
benchmark-baseline-results.json in this directory (run 2026-12-19).
Leakage guard: ack/close/downtime/escalation fields are post-detection
and are never used as inputs; sim_ outcomes are never inputs to S1/S2
features beyond the tier label defined by the published rule.
"""
import argparse, collections, csv, hashlib, json, pathlib, random, statistics

def mae(pred, actual):
    return statistics.mean(abs(p - a) for p, a in zip(pred, actual))

def auprc(scores, labels):
    # Average precision with ties grouped by distinct score threshold.
    # Per-item ordering inside a tie would inflate the score; grouping
    # makes a constant score yield AUPRC = prevalence, as it should.
    positives = sum(labels); tp = fp = 0; prev_recall = 0.0; area = 0.0
    for threshold in sorted(set(scores), reverse=True):
        for score, label in zip(scores, labels):
            if score == threshold:
                if label: tp += 1
                else: fp += 1
        recall = tp / positives
        area += (recall - prev_recall) * (tp / (tp + fp))
        prev_recall = recall
    return area

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("andonlife_csv"); ap.add_argument("syndeploy_csv")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    andon = list(csv.DictReader(open(args.andonlife_csv, newline="")))
    syn = list(csv.DictReader(open(args.syndeploy_csv, newline="")))

    # A1/A2 temporal split: train months 1-8, test months 11-12 (9-10 gap)
    tr = [r for r in andon if int(r["month"]) <= 8]
    te = [r for r in andon if int(r["month"]) >= 11]
    def median_of(rows, key):
        return statistics.median(float(r[key]) for r in rows)
    global_med = median_of(tr, "resolve_minutes")
    cat_groups = collections.defaultdict(list)
    ct_groups = collections.defaultdict(list)
    for r in tr:
        cat_groups[r["category"]].append(float(r["resolve_minutes"]))
        ct_groups[(r["category"], r["trigger_source"])].append(float(r["resolve_minutes"]))
    cat_med = {k: statistics.median(v) for k, v in cat_groups.items()}
    ct_med = {k: statistics.median(v) for k, v in ct_groups.items()}
    y = [float(r["resolve_minutes"]) for r in te]
    a1 = {"n_train": len(tr), "n_test": len(te),
          "global_median_MAE": round(mae([global_med] * len(te), y), 2),
          "category_median_MAE": round(mae([cat_med[r["category"]] for r in te], y), 2),
          "category_x_trigger_median_MAE": round(mae(
              [ct_med.get((r["category"], r["trigger_source"]), cat_med[r["category"]])
               for r in te], y), 2)}
    prev = statistics.mean(int(r["escalated"]) for r in tr)
    cat_rate = {c: statistics.mean(int(r["escalated"]) for r in tr if r["category"] == c)
                for c in cat_med}
    labels = [int(r["escalated"]) for r in te]
    a2 = {"test_prevalence": round(statistics.mean(labels), 4),
          "constant_AUPRC": round(auprc([prev] * len(te), labels), 4),
          "category_rate_AUPRC": round(auprc([cat_rate[r["category"]] for r in te], labels), 4)}

    # S2 exact composite recompute
    weights = [.20, .20, .15, .15, .15, .15]
    cols = ["network_score", "data_quality_score", "ot_security_score",
            "leadership_engagement_score", "workforce_readiness_score",
            "change_capacity_score"]
    mismatches = sum(
        abs(round(sum(float(r[c]) * w for c, w in zip(cols, weights)), 1)
            - float(r["readiness_composite"])) > 0.05 for r in syn)

    # S1 tier-mean vs global mean, repeated 5-fold x10 (seeds 1000..1009)
    targets = ["sim_onboarding_weeks", "sim_blocker_events",
               "sim_data_completeness_pct", "sim_adoption_6mo_pct"]
    s1 = {}
    for target in targets:
        global_err, tier_err = [], []
        for rep in range(10):
            idx = list(range(len(syn)))
            random.Random(1000 + rep).shuffle(idx)
            folds = [idx[i::5] for i in range(5)]
            for fold in folds:
                fold_set = set(fold)
                train = [syn[i] for i in idx if i not in fold_set]
                test = [syn[i] for i in fold]
                gmean = statistics.mean(float(r[target]) for r in train)
                tiers = {t: statistics.mean(float(r[target]) for r in train
                                             if r["readiness_tier"] == t)
                         for t in set(r["readiness_tier"] for r in train)}
                global_err.append(mae([gmean] * len(test),
                                      [float(r[target]) for r in test]))
                tier_err.append(mae([tiers[r["readiness_tier"]] for r in test],
                                    [float(r[target]) for r in test]))
        s1[target] = {"global_mean_MAE": round(statistics.mean(global_err), 3),
                      "tier_mean_MAE": round(statistics.mean(tier_err), 3)}

    out = {"label": "Synthetic benchmark - generator/rubric recovery only, "
                    "not real-world performance",
           "A1_temporal": a1, "A2_temporal": a2,
           "S2_composite_mismatches": mismatches,
           "S1_repeated5foldx10": s1,
           "hashes": {pathlib.Path(p).name: hashlib.sha256(open(p, "rb").read()).hexdigest()
                      for p in (args.andonlife_csv, args.syndeploy_csv)}}
    text = json.dumps(out, indent=2)
    print(text)
    if args.out:
        open(args.out, "w").write(text + "\n")

if __name__ == "__main__":
    main()
