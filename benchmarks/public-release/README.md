# Synthetic industrial-AI governance artifacts: cards, benchmarks, examples

Companion reuse pack for three already-published artifacts by
Surya Teja Chayanam (ORCID 0009-0006-1284-0770). This pack adds dataset
and software cards, benchmark task definitions, seeded baseline results,
a leaderboard, worked examples, and a validator checklist. It is not a
new dataset or software release and mints no new DOI; cite the artifacts
below.

## Honest labels - read first

- ANDONLIFE-6000 and SYNDEPLOY-240 are **fully synthetic datasets**. No
  real operational, site, company, plant, program, or personal data are
  included, and no real program figures were used as seeds or parameters.
- Multi-Site Decision Governance (ADIV toolkit) ships generic templates
  with **synthetic examples only. No deployment or adoption is claimed**,
  and nothing here demonstrates operational effectiveness or safety.
- Every benchmark number in this pack is labelled: **"Synthetic
  benchmark - generator/rubric recovery only, not real-world
  performance."** A good score shows a method recovers structure the
  published generator or rubric put in. It is never evidence about a
  real factory, rollout, vendor, or program.
- Downloads, forks, and stars are not citations and not adoption proof.

## The three artifacts - cite the concept DOI, pin the version DOI

Cite the **concept DOI** for a general reference to an artifact (it
always resolves to the latest version) and the **version DOI** for the
exact version you used, for reproducibility.

| Artifact | Type | Concept DOI (cite generally) | Version DOI (pin exact version) | Licence |
|---|---|---|---|---|
| ANDONLIFE-6000 | Synthetic dataset, 6,000 Andon event-lifecycle records | [10.5281/zenodo.23649336](https://doi.org/10.5281/zenodo.23649336) | [10.5281/zenodo.25312430](https://doi.org/10.5281/zenodo.25312430) (v3) | CC BY 4.0 data; MIT generator |
| SYNDEPLOY-240 | Synthetic dataset, 240 multi-site IIoT deployment-planning records | [10.5281/zenodo.23648011](https://doi.org/10.5281/zenodo.23648011) | [10.5281/zenodo.23648012](https://doi.org/10.5281/zenodo.23648012) (v1) | CC BY 4.0 data; MIT generator |
| Multi-Site Decision Governance (ADIV: Authority, Disposition, Implementation, Verification) | Software / templates, synthetic examples only | [10.5281/zenodo.25316554](https://doi.org/10.5281/zenodo.25316554) | [10.5281/zenodo.25316555](https://doi.org/10.5281/zenodo.25316555) (v0.1.1) | Apache-2.0 |

Source repository for the toolkit:
https://github.com/tejaa92/multi-site-decision-governance
Publications page: https://tejaa92.github.io/publications/

BibTeX for all three: `citations/publications.bib`. `CITATION.cff` at the
root of this pack is the drop-in citation file for the ADIV toolkit
repository (GitHub "Cite this repository").

## What is in this pack

- `cards/` - one card per artifact: contents, deterministic generator
  rules that must be disclosed in any reuse, intended use, out-of-scope
  use, baselines already run, citation route.
- `benchmarks/dataset-benchmark-tasks.md` + `benchmarks/benchmarks.json`
  - 16 benchmark tasks (ANDONLIFE A1-A6, SYNDEPLOY S1-S5, ADIV D1-D5)
  with splits, seeds, leakage guards, and reporting columns. Tasks
  A1, A2, S1, S2 have seeded self baselines; the rest are designed, not
  run, and D1-D5 additionally await a versioned synthetic corpus.
- `benchmarks/benchmark-baseline-results.json` - the seeded baselines
  run 2026-12-19 (self), with input file hashes.
- `benchmarks/run_baselines.py` - standard-library-only script that
  reproduces those baselines from the two dataset CSVs.
- `benchmarks/benchmark-leaderboard.md` + `.csv` - leaderboard rules and
  the seeded rows. Independent rows are empty awaiting logged runs; no
  row without a logged run, no ranking across different splits.
- `examples/` - temporal-baseline script, wave-sequencing exercise, and
  a synthetic ADIV record whose Verification gate fails and stays
  visible. See `examples/README-examples.md`, including its schema-check
  warning for the JSON example.
- `validator/validator-checklist.md` - ADIV replicator checklist,
  including adversarial checks.
- `validator/validate_examples.py` - standard-library-only structural
  check of this pack (JSON/CSV parse, synthetic notices present, failed
  gate stays failed, concept/version DOIs present). It does not replace
  the toolkit's own `tools/validate.py` schema validation.
- `checksums.sha256` - SHA-256 of every other file in this pack.
- `RELEASE-CHECKLIST.md` - maintainer release decision and steps
  (repository-only vs new Zenodo version). Not part of the citable
  artifacts.

## Seeded baselines at a glance (synthetic only, self, 2026-12-19)

- A1 resolve minutes, temporal split train months 1-8 (n=3971), test
  months 11-12 (n=1012): MAE global median 41.06, category median
  36.55, category x trigger median 36.51.
- A2 escalation, same split: prevalence 0.2974, constant AUPRC 0.2974,
  category-rate AUPRC 0.4137.
- S2 readiness composite: exact recompute, 0 mismatches / 240.
- S1 simulated outcomes, repeated 5-fold x10: tier-mean beats global
  mean on all four `sim_` targets (adoption MAE 7.753 vs 8.247).

Deterministic generator rules (for example escalated forced when
resolve_minutes > 120; composite is a published weighted mean) are
disclosed on the cards. Recovering them is generator recovery, not a
factory finding, and leakage inputs are excluded per task.

## Reuse and reporting

Use an artifact where it fits your method, teaching, or replication
need. Report: artifact version DOI, split and seed, leakage inputs
excluded, code link, date, and whether the run is independent, self, or
co-author. Negative findings and failed replications are publishable
results; report them as found. Keep real site names, thresholds, and
incident data out of public issues and examples.

Citation follows normal scholarly practice for the DOI version used.
No citation is requested as a condition of use.
