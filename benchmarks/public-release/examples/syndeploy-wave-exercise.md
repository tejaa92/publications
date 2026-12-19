# SYNDEPLOY-240 wave-sequencing exercise (synthetic)

Dataset DOI 10.5281/zenodo.23648012. All 240 sites synthetic; sim_
outcomes are generator functions, not forecasts.

## Step 1 - verify before modelling (30 min)
Recompute readiness_composite as weighted mean of six dimension scores
(0.20 network, 0.20 data quality, 0.15 OT security, 0.15 leadership,
0.15 workforce, 0.15 change capacity). Check tier thresholds
(high >=65, medium 50-64.9, low <50) and assigned_wave gated rule.
Expected: 0 composite mismatches / 240 (already-run baseline).
Report any mismatch as found - negative replication is a result.

## Step 2 - capacity-constrained re-sequencing
Impose a stated constraint (e.g. max N sites per wave - your choice,
label it yours, not the dataset's). Reassign respecting the minimum-
dimension gate. Table: site, composite, tier, original wave, new wave,
reason moved (capacity / gate / composite rank). No sim_ outcome may
justify a move: outcomes are downstream of readiness by construction.

## Step 3 - sensitivity
Perturb one weight at a time (+/-0.05, renormalise), recount tier/wave
changes. State plainly: sensitivity of a synthetic rule, not evidence
about real rollout risk.

## Write-up checklist
Synthetic label in title/abstract; seed 42 + version DOI; deterministic
rules disclosed; no cost/benefit claims (no such fields); no real-site
language. Cite dataset DOI version used.
