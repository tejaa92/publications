# Benchmark leaderboard template - ANDONLIFE / SYNDEPLOY / ADIV

RULES: Synthetic benchmark - generator/rubric recovery only, not
real-world performance. Every row needs: task ID (benchmarks.json),
artifact version DOI, split + seed, leakage inputs excluded list,
code link, date, author, independent/self/coauthor classification.
No row without a logged run. No ranking across different splits.
Deterministic generator rules disclosed per dataset card.
Downloads/forks/stars are not citations and never leaderboard rows.

## Seeded baselines (already run 2026-12-19, self)
| Task | Split | Method | Metric | Result | Class |
|---|---|---|---|---|---|
| A1 resolve | train m1-8 n3971 / test m11-12 n1012 | global median | MAE min | 41.06 | self |
| A1 resolve | same | category median | MAE min | 36.55 | self |
| A1 resolve | same | category x trigger median | MAE min | 36.51 | self |
| A2 escalation | same | constant | AUPRC | 0.2974 (=prevalence) | self |
| A2 escalation | same | category rate | AUPRC | 0.4137 | self |
| S2 composite | all 240 | recompute weighted mean | mismatches | 0 | self |
| S1 sim outcomes | repeated 5-fold x10 | tier mean vs global mean | MAE adoption | 7.753 vs 8.247 | self |

## Empty sections awaiting independent runs
ANDONLIFE A-tasks / SYNDEPLOY S-tasks / ADIV D1-D5 (synthetic corpus
still to be built - no D row until corpus + rubric versioned).
Use benchmark-leaderboard.csv; one row per run, never overwrite a row,
corrections are new rows referencing the old.
