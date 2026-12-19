# Dataset card: ANDONLIFE-6000 (synthetic)

- Title: ANDONLIFE-6000: A Synthetic Andon Event-Lifecycle Dataset for
  Exception-Management Research
- Author: Surya Teja Chayanam (ORCID 0009-0006-1284-0770)
- Version DOI: 10.5281/zenodo.25312430 (v3) | Concept: 10.5281/zenodo.23649336
- Licence: CC BY 4.0 (data); MIT (generation script)
- Site: https://tejaa92.github.io/publications/andonlife-6000/

## What it is
6,000 synthetic Andon event-lifecycle records, CSV + JSON, generator
generate_eandon_events.py, data dictionary + validation notes in
DATA-DICTIONARY-AND-VALIDATION.md. Fields: event_id, facility_id,
facility_archetype, month, shift, category, trigger_source, ack_minutes,
resolve_minutes, close_minutes, escalated, escalation_level,
downtime_minutes, final_state. 40 synthetic facilities, 12 synthetic
months, generation seed 7 (benchmarks.json).

## Synthetic label - travels with every use
All records simulated by the published generator. No real operational or
personal data; no real program figures used as seeds/parameters.
Deterministic structure to disclose in any reuse: escalated forced when
resolve_minutes > 120; escalation_level 2 when > 240; close = resolve +
lognormal lag (median 18 min); downtime nonzero only for
equipment_downtime; final_state closed for all records. Models that
"discover" these rules recover the generator, not factory behaviour.

## Intended use / out of scope
Intended: exception-management method development, escalation-policy
teaching, lifecycle/temporal-split exercises, validator testing.
Out of scope: estimating real resolve times, staffing, downtime cost,
or any real plant performance; training production alerting thresholds.
No deployment or adoption is claimed for this dataset.

## Baselines already run (synthetic only)
Temporal split train months 1-8 (n=3971), test months 11-12 (n=1012):
resolve-minutes MAE global median 41.06, category median 36.55,
category x trigger 36.51. Escalation: prevalence 0.2974, constant
AUPRC 0.2974, category-rate AUPRC 0.4137. Label: synthetic
generator recovery only, not real-world performance.
Source: ../benchmarks/benchmark-baseline-results.json (run 2026-12-19, self)

## Citation
Cite version DOI for exact artifact used; concept DOI for all versions.
BibTeX on site page. Related descriptor under review (DATA-00142-2026)
is not yet citable as published - cite dataset DOI, not descriptor.
