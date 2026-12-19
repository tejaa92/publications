# Software card: Multi-Site Decision Governance (ADIV toolkit)

- Author: Surya Teja Chayanam (ORCID 0009-0006-1284-0770)
- Version DOI: 10.5281/zenodo.25316555 (v0.1.1) | Concept: 10.5281/zenodo.25316554
- Licence: Apache-2.0
- Repo: https://github.com/tejaa92/multi-site-decision-governance
- Site: https://tejaa92.github.io/publications/multi-site-decision-governance/

## What it is
Generic decision-rights and ADIV templates with synthetic examples only.
ADIV = Authority, Disposition, Implementation, Verification - four gates
on one decision record. Ships: gate/decision-rights/escalation/autonomy-
boundary/rollout-wave/adoption-reporting docs; JSON Schemas
(decision-record, autonomy-boundary; zones autonomous /
approval_required / never_automated); blank CSV templates; two synthetic
worked examples; tools/validate.py (stdlib only); tests; CITATION.cff.

## Honest limits - travels with every use
No deployment or adoption is claimed. Examples are invented plants/roles/
identifiers/dates/outcomes illustrating record structure only; they do
not demonstrate operational effectiveness or safety. Validator checks
structure + cross-field governance rules; a structurally valid record
may document a failed/pending gate, and validity does not prove
authority was real, evidence truthful, or a recommendation safe.
Non-bending rules: autonomy never removes human stop; time-limit expiry
escalates, never auto-approves; safety-relevant decisions require human
approval or are blocked.

## Intended use / out of scope
Intended: teaching decision governance, record-design exercises,
independent replication/validation from public release, conformance
testing on synthetic corpora (tasks D1-D5, corpus still to be built).
Out of scope: unattended operational actuation; claiming adoption,
endorsement, or client use; entering real site/threshold/incident data
into public issues/examples.

## Citation
Version DOI for exact release; concept DOI for all versions.
CITATION.cff in repo. SysCon paper decision Jan 6 2027 - until published,
cite software DOI, not the paper.
