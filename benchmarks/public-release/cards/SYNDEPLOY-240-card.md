# Dataset card: SYNDEPLOY-240 (synthetic)

- Title: SYNDEPLOY-240: A Synthetic Multi-Site Industrial IoT Deployment
  Planning Dataset for Rollout Sequencing Research
- Author: Surya Teja Chayanam (ORCID 0009-0006-1284-0770)
- Version DOI: 10.5281/zenodo.23648012 (v1) | Concept: 10.5281/zenodo.23648011
- Licence: CC BY 4.0 (data); MIT (generator script)
- Site: https://tejaa92.github.io/publications/syndeploy-240/

## What it is
240 synthetic industrial sites, 26 attributes each: archetype/size/region
bands, lines, equipment, network readiness, historian/MES/ERP presence,
six readiness dimensions (network, data quality, OT security, leadership
engagement, workforce readiness, change capacity), maintenance maturity,
prior pilot, readiness composite + tier, gated wave assignment, four
simulated outcomes (sim_onboarding_weeks, sim_blocker_events,
sim_data_completeness_pct, sim_adoption_6mo_pct). Seeded Python
(standard library only, seed 42); CSV byte-identical across regenerations.

## Synthetic label - travels with every use
No real program data used as seeds/parameters; no record describes a
real site/company/plant/program. Deterministic structure to disclose:
composite = weighted mean of six scores (0.20,0.20,0.15,0.15,0.15,0.15);
tier thresholds high >=65, medium 50-64.9, low <50; wave = gated rule on
composite + minimum dimension; sim_ outcomes = published functions of
readiness + Gaussian noise. Predicting sim_ from readiness recovers the
generator. There are no cost/benefit fields - do not describe any.

## Intended use / out of scope
Intended: rollout-sequencing method development, readiness-gate teaching,
wave-assignment under capacity constraints, sensitivity exercises.
Out of scope: real site selection, investment sequencing, vendor or
plant benchmarking, adoption forecasting for any real program.

## Baselines already run (synthetic only)
Readiness composite exact, 0 mismatches / 240. Repeated 5-fold x10
tier-mean beats global mean on all 4 sim targets (adoption MAE 7.753 vs
8.247; onboarding 2.109 vs 2.19; blockers 1.497 vs 1.654; completeness
6.133 vs 6.636). Label: synthetic generator recovery only.
Source: ../benchmarks/benchmark-baseline-results.json (run 2026-12-19, self)

## Citation
Version DOI for exact artifact; concept DOI for all versions. Descriptor
gated Mar 2027 - until published, cite dataset DOI only.
