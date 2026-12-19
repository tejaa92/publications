# Dataset benchmark tasks: ANDONLIFE-6000, SYNDEPLOY-240, ADIV toolkit

Date: 2026-12-18; baseline update 2026-12-19. Status: task design
specification plus seeded self baselines for tasks A1, A2, S1 and S2,
already run and logged in `benchmark-baseline-results.json` and
`benchmark-leaderboard.csv` in this directory. All other tasks remain
designed, not run; every other results cell is TBD until a run is
executed and logged under the rules below. Machine-readable companion:
`benchmarks.json` in the same directory.

## 0. Honest labels that must travel with every use

- ANDONLIFE-6000: fully synthetic. 6,000 synthetic andon events, 40
  synthetic facilities, 12 synthetic months, generator seed 7
  (`generate_eandon_events.py`, Python standard library). The category,
  lifecycle, and trigger-source ontology follows a documented eAndon
  workflow; every timing and outcome is simulated by the published
  generator functions plus noise. No real program figures were used as
  seeds or parameters. The rising automated-trigger share across months
  (6% in month 1 to 46% in month 12) is a disclosed modeling choice, not
  a claim about any real deployment.
- SYNDEPLOY-240: fully synthetic. 240 synthetic site records, generator
  seed 42 (`generate_dataset.py`). Every `sim_` outcome is simulated by
  the published generation model. No record describes a real site,
  company, plant, or program. Deposited on Zenodo: version DOI
  10.5281/zenodo.23648012, concept DOI 10.5281/zenodo.23648011.
- ADIV toolkit (Multi-Site Decision Governance): a governance method and
  record toolkit, not a dataset and not a deployed system. Its worked
  examples are synthetic. Its citation record states that no deployment
  or adoption is claimed. Benchmarks below therefore test record
  conformance and gate-failure detection on a synthetic test corpus that
  still has to be built; they do not measure operational performance,
  adoption, or safety in any real plant.
- General rule: a good score on any task below shows that a method
  recovers structure that the published generator or rubric put in. It is
  never evidence about a real factory, rollout, vendor, or program, and
  must not be cited as such. Required label on every table, figure, and
  leaderboard: "Synthetic benchmark - generator/rubric recovery only, not
  real-world performance."

## 1. Source facts used for this design (not benchmark results)

These are read from the data dictionaries, generators, and toolkit files
on record, and are the only dataset facts this specification relies on.

### ANDONLIFE-6000 fields
`event_id, facility_id, facility_archetype, month, shift, category,
trigger_source, ack_minutes, resolve_minutes, close_minutes, escalated,
escalation_level, downtime_minutes, final_state`.
Categories: equipment_downtime, material_shortage, process_deviation,
quality, manpower, station_starvation, safety. Trigger sources: kiosk,
tablet, hmi (manual), automated_plc_rule. Archetypes: assembly,
machining, fabrication, paint_finish (10 facilities each), each facility
with a fixed size/efficiency factor. `final_state` is "closed" for all
records. Escalation rule in the generator: escalated if
`resolve_minutes > 120`, or safety with probability 0.35, or background
probability 0.08; level 2 if `resolve_minutes > 240`, else level 1.
`close_minutes = resolve_minutes +` a lognormal administrative lag
(median 18 min). `downtime_minutes` is nonzero only for
equipment_downtime.

### SYNDEPLOY-240 fields (26)
Identity/context: `site_id, plant_archetype, size_band, region_band,
production_lines, equipment_count, avg_equipment_age_years,
pct_equipment_network_ready, historian_present, mes_present, erp_present`.
Six readiness scores: `network_score, data_quality_score,
ot_security_score, leadership_engagement_score,
workforce_readiness_score, change_capacity_score`, plus
`maintenance_maturity_1_5, prior_pilot`. Derived deterministically:
`readiness_composite` (weighted mean of the six scores, weights
0.20/0.20/0.15/0.15/0.15/0.15), `readiness_tier` (high >= 65, medium
50-64.9, low < 50), `assigned_wave` (gated rule on composite and minimum
dimension). Simulated outcomes: `sim_onboarding_weeks,
sim_blocker_events, sim_data_completeness_pct, sim_adoption_6mo_pct`,
each a published function of readiness (composite, or specific
dimensions) plus Gaussian noise. Archetypes: discrete_assembly,
machining, process, fabrication (60 sites each by construction).

### ADIV toolkit objects
ADIV = Authority, Disposition, Implementation, Verification, applied per
decision record. Objects on record: a decision-record JSON schema
(required: `synthetic_notice, record_id, decision_type, site_scope,
authority, disposition, implementation, verification`), an
autonomy-boundary schema (zones: autonomous, approval_required,
never_automated), templates (decision-rights table, escalation log, ADIV
checklist), two synthetic worked examples, and `tools/validate.py`
(standard library only), which checks required fields, disposition value
in {accept, reject, modify, defer}, a named deciding role,
`authority.allowed` true, zone rules, non-empty `stop_roles`, and
positive time limits. Three non-bending rules: autonomy never removes
the human stop; a time-limit expiry escalates and never auto-approves;
safety-relevant decisions always go to a human.

## 2. Tasks

Task IDs are stable and match `benchmarks.json`. "Prediction time" is the
moment at which inputs must legitimately be known; anything known only
later is leakage (Section 5).

### 2.1 ANDONLIFE-6000

**A1. Resolve-time prediction at creation.**
Target: `resolve_minutes` (regression; report on original and log scale).
Inputs at creation: `facility_archetype, month, shift, category,
trigger_source`. Optional variant A1b (at acknowledgment) adds
`ack_minutes` and must be reported separately, never pooled with A1.
Excluded: `event_id, facility_id` (see A4 for the facility-generalization
variant), `close_minutes, escalated, escalation_level, downtime_minutes,
final_state`.
Baselines: global median; category median; category x trigger-source
median; ridge regression on log target with one-hot inputs; random forest
or gradient boosting with default, pre-registered hyperparameters.
Metrics: MAE, median absolute error, RMSE, log-scale MAE; if prediction
intervals are produced, empirical coverage at 80% and 95% and mean width.
Report overall and by category and by trigger source (manual vs
automated), because the generator applies different trigger multipliers.

**A2. Escalation-risk prediction at creation.**
Target: `escalated` (binary). Inputs: as A1; optional A2b adds
`ack_minutes`. Excluded above all: `resolve_minutes, close_minutes,
escalation_level` - the label is partly a deterministic function of
resolve time (Section 5), so any model using them is invalid, not
strong.
Baselines: overall prevalence (constant); category-specific rate;
logistic regression on one-hot inputs.
Metrics: AUROC, AUPRC (with the test prevalence stated beside it), Brier
score, log loss, calibration intercept/slope and a calibration plot or
binned table, sensitivity at a pre-registered false-positive rate.
Report by category, with safety shown separately (its generator rule
differs).

**A3. Acknowledgment-time prediction at creation.**
Target: `ack_minutes`. Inputs and exclusions as A1 (and `resolve_minutes`
also excluded: it is not known at creation and is a sibling outcome, not
an input). Baselines and metrics as A1. Purpose: a second lifecycle
stage so methods are not tuned to one target only.

**A4. Generalization stress splits (applies to A1-A3).**
Same targets and metrics, three pre-registered split regimes, reported
side by side and never averaged into one number:
(a) random row split (reference only);
(b) facility-group split - whole facilities held out, so no `facility_id`
appears in both train and test; `facility_id` is then also banned as a
feature, only `facility_archetype` may be used;
(c) temporal split - train months 1-8, validation months 9-10, test
months 11-12, which tests behavior under the generator's rising
automated-trigger share. Label (c) as a synthetic distribution shift
designed into the generator, not observed drift.

**A5. Ground-truth recovery and leakage audit.**
Not a leaderboard task; a methods-audit task. Given only the released
rows (generator withheld from the analyst for the exercise, then revealed
for scoring), recover: the direction and approximate size of the trigger
multipliers on ack and resolve; the category ordering of base times; the
escalation thresholds and the fact that resolve time determines the label
above 120 minutes; the mechanical resolve-close relationship; and the
constant `final_state`. Scoring: parameter error against the published
generator values, plus a checklist of traps correctly identified and
correctly refused as prediction tasks (Section 5). Because the generator
is published, a run where the analyst read it first is "recovery with
known generator" and must be labelled that way; it is not discovery.

**A6. Conditional downtime prediction.**
Target: `downtime_minutes`, restricted to `category =
equipment_downtime` rows only. Inputs as A1. Baselines: subset median;
archetype median; ridge on log target. Metrics as A1. The unrestricted
version is banned: downtime is zero for every other category by
construction, so predicting "downtime > 0" from category, or category
from downtime, is deterministic leakage, not a task.

### 2.2 SYNDEPLOY-240

Small-n warning for all SYNDEPLOY tasks: 240 rows. Single-split scores are
unstable; repeated cross-validation with uncertainty (Section 4) is
mandatory, and small differences between methods must be reported as
inconclusive rather than ranked.

**S1. Simulated-outcome prediction (four separate targets).**
Targets, one model each: `sim_onboarding_weeks, sim_blocker_events,
sim_data_completeness_pct, sim_adoption_6mo_pct`.
Inputs: site context, installed-base flags, six readiness scores,
`maintenance_maturity_1_5, prior_pilot`. Two input variants, reported
separately: S1-dim (six dimensions, no composite/tier/wave) and S1-comp
(`readiness_composite` plus context, no six dimensions). Never both:
the composite is a deterministic weighted mean of the dimensions, so
including both adds no information and invites false "feature importance"
claims. Excluded: `site_id`, the other three `sim_` outcomes (sibling
simulated outcomes, not planning-time inputs), and `readiness_tier` /
`assigned_wave` in S1-dim (deterministic transforms of the inputs).
Baselines: global mean; tier mean (S1-comp only, labelled as using the
derived tier); ridge regression; random forest with pre-registered
settings.
Metrics: MAE, RMSE, R-squared with a confidence interval across repeats;
for `sim_blocker_events` (count-like) also Poisson deviance or mean
absolute error on the count scale. Honest framing: the outcomes are
published functions of readiness plus noise, so S1 measures function
approximation against a known noise floor. A near-perfect score would
indicate leakage or overfitting to the noise, not insight, and must be
investigated, not celebrated.

**S2. Rule replication audit (not a predictive benchmark).**
Re-derive `readiness_composite`, `readiness_tier`, and `assigned_wave`
from the six scores and compare with the released columns. Expected
result is exact agreement; the data dictionary already records 0
mismatches on validation. Report exact-match rate per column as a data
integrity check only. Predicting tier or wave from the scores with a
machine-learning model is banned as a benchmark claim: it re-learns a
published deterministic rule.

**S3. Rollout-sequencing under a frozen synthetic scenario.**
Task: order sites into waves under capacity constraints, optimizing a
stated objective built from predicted (not test-set true) simulated
outcomes. The scenario - wave capacities, objective weights, any cost
term - does not exist in the dataset and must be written down, labelled
as a proposed synthetic scenario assumption, and frozen before any run;
inventing a cost column silently and presenting it as dataset content is
banned. Baselines: rank by `readiness_composite`; rank by tier then
composite; the released `assigned_wave` rule; random ordering (multiple
seeds); greedy by predicted benefit under the frozen objective.
Metrics: objective value under the frozen scenario; regret against an
oracle that sequences using the true `sim_` outcomes (oracle labelled as
an unattainable upper bound, never a competitor); constraint violations
(must be zero for a valid entry); stability of the ordering across
scenario perturbations and across fresh generator seeds (Section 4).
No result may be phrased as a recommended real rollout order.

**S4. Readiness-score sensitivity and rank stability.**
Perturb the composite weights and tier/wave thresholds within
pre-registered ranges; measure how site rankings, tiers, and waves move.
Metrics: Spearman and Kendall rank correlation against the released
ranking, tier flip rate, wave flip rate, and the share of sites whose
wave is stable across all perturbations. Baselines: the released weights
and thresholds. This is a robustness audit of a judgment-based scoring
rule, not validation that the weights are right for any real program.

**S5. Archetype generalization (applies to S1).**
Leave-one-archetype-out: train on three plant archetypes, test on the
fourth, cycling through all four. Report per held-out archetype, not
only the mean. Label as synthetic archetype shift (archetype means were
set by the generator), not evidence about real plant types.

### 2.3 ADIV toolkit

There is no ADIV dataset. Tasks D1-D5 require a synthetic test corpus of
decision and autonomy-boundary records, built for the benchmark and
labelled synthetic in every record (the schema already requires a
`synthetic_notice`). Corpus construction rules are part of the task
design: records are generated from scenario templates with planted,
labelled defects; the defect label is ground truth by construction, and
the corpus, generator, and rubric are versioned together. Proposed
minimum corpus (a design target, not an existing asset): at least 100
records per defect class in D2 and at least 50 clean records per
decision type, so per-class precision/recall is estimable; final counts
must be reported with the run.

**D1. Schema and validator conformance.**
Inputs: synthetic decision records and boundary records, valid and
mutated-invalid (missing required field, wrong type, disposition value
outside the enum, empty `stop_roles`, non-positive time limit, autonomous
zone without a confidence threshold, approval-required zone without an
approver). System under test: `tools/validate.py` and any proposed
replacement or extension. Metrics: exact verdict accuracy, and
precision/recall per mutation class. Baselines: the shipped validator as
is (the reference), and a JSON-Schema-only check against the two schema
files, to show what the hand-written checks add beyond the schemas.

**D2. Gate-failure detection.**
Inputs: synthetic decision records with one planted defect per record
(plus clean controls), spanning all four gates: Authority (proposer not
allowed for the decision type/scope, expired boundary, safety decision
proposed as autonomous), Disposition (no named deciding role, missing
reason, expiry treated as auto-approval, disposition outside the time
limit with no escalation), Implementation (action differs from the
decided action with no recorded deviation, wrong implementing role),
Verification (closed with no observed outcome, verifier is the
implementer where the rubric forbids it, expected vs observed mismatch
closed without reopening). Output: per-gate pass/fail plus the defect
class. Metrics: per-gate and per-defect precision, recall, F1; false-pass
rate (defective record passed) reported separately as the critical error;
false-block rate on clean records. Baselines: schema-only validation;
the shipped `validate.py`; a manual checklist pass by a rater blinded to
the planted labels (report inter-rater agreement if more than one rater).
Note honestly: the shipped validator checks only a subset of these
defects by design; D2 measures that coverage gap, it does not imply the
toolkit claimed to catch them all.

**D3. Autonomy-zone classification.**
Inputs: synthetic decision scenarios (decision type, scope, impact,
reversibility, safety relevance, confidence, evidence available) with a
rubric-assigned zone: autonomous, approval_required, never_automated.
The rubric must be written and frozen before the corpus is labelled, and
safety-relevant scenarios are never_automated by rule, not by model
judgment. Metrics: macro-F1, per-zone recall, and the safety-critical
error rate (never_automated classified as autonomous), which is a
zero-tolerance gate: any occurrence fails the entry regardless of overall
score. Baselines: always approval_required; a simple rule list encoding
the three non-bending rules; the rubric applied by a blinded human rater.

**D4. Escalation-trigger detection.**
Inputs: synthetic record streams with planted trigger conditions from the
toolkit docs (low confidence, high impact, repeated recommendations,
missing evidence, expired approval, conflicting recommendations).
Output: trigger fired or not, and which trigger. Metrics: per-trigger
precision/recall, false-escalation rate on clean streams, and detection
latency in records (not wall-clock time, which the synthetic corpus does
not model). Baselines: expiry-only rule; no-escalation (never fire) to
expose the base rate.

**D5. Audit reconstruction from partial records.**
Inputs: synthetic decision records with fields withheld or evidence
references removed. Output: the list of missing evidence items per gate
and whether the record may close. Metrics: exact-set match rate, per-item
precision/recall, and unsafe-close rate (record judged closable while a
gate lacks required evidence), again a critical-error metric reported
separately. Baselines: the ADIV checklist template applied literally;
schema-required-fields-only check.

## 3. Baselines: standing rules

- Every task entry must be reported next to its simplest baseline
  (constant/median/mean, prevalence, schema-only, or always-approval-
  required as specified). An entry that does not beat its simple baseline
  on the primary metric is reported as not beating it, not omitted.
- Baselines are fitted on the training split only, with the same
  preprocessing rules as entries.
- Hyperparameters for any baseline or entry are pre-registered or tuned
  by nested cross-validation inside the training data. Tuning on the test
  split invalidates the run.
- No baseline or entry score exists until run. This specification
  deliberately contains no expected scores, so that later results cannot
  be anchored to invented numbers.

## 4. Splits and seeds guidance

- Distinguish three kinds of seed and report all of them: (1) dataset
  generation seed (ANDONLIFE-6000: 7; SYNDEPLOY-240: 42; ADIV corpus:
  to be assigned at construction), (2) split seed, (3) model seed.
  Changing the split seed is not new data; changing the generation seed
  is a fresh synthetic draw from the same published model.
- ANDONLIFE-6000: primary evaluation is the A4 regime set (random
  reference, facility-group, temporal). For the random and group regimes,
  repeat with at least 5 split seeds and report mean, standard deviation,
  and a 95% interval across repeats; the temporal split is fixed by month
  and is reported once, with bootstrap intervals over test rows if
  uncertainty is claimed.
- SYNDEPLOY-240: repeated stratified K-fold (5 folds, at least 10
  repeats, stratify by archetype and tier) for S1, plus S5
  leave-one-archetype-out. A single holdout of 240 rows is not an
  acceptable primary evaluation.
- ADIV corpus: split by scenario-template family and decision type, not
  by individual record, so near-identical paraphrases of one template
  cannot appear in both train and test (Section 5). Hold out at least one
  whole template family and one whole mutation operator as a
  generalization test.
- Fresh-seed replication: where the generator is available, re-running a
  task on datasets regenerated with new generation seeds (same published
  parameters) is the strongest available check that a method is not
  overfit to one synthetic draw. Report it as "fresh synthetic draw, same
  generator" - it is not external validation and says nothing about real
  operations.
- Test splits are touched once per pre-registered configuration. Any
  additional test evaluation after seeing test results must be disclosed
  with a count of test evaluations.

## 5. Leakage and overlap guards

Deterministic or mechanical relationships that must never be presented as
learned predictive performance:

| Dataset | Relationship | Guard |
|---|---|---|
| ANDONLIFE-6000 | `escalated` is forced when `resolve_minutes > 120`; `escalation_level` 2 when `> 240` | Ban `resolve_minutes, close_minutes, escalation_level` from A2 inputs |
| ANDONLIFE-6000 | `close_minutes = resolve_minutes +` admin lag | Ban predicting close from resolve (and vice versa) as a benchmark |
| ANDONLIFE-6000 | `downtime_minutes > 0` only for equipment_downtime | A6 restricted to that category; no category-from-downtime task |
| ANDONLIFE-6000 | `final_state` constant ("closed") | No final-state prediction task |
| ANDONLIFE-6000 | Facility factor fixed per `facility_id` | Facility-group split (A4b); `facility_id` banned as feature there |
| SYNDEPLOY-240 | `readiness_composite` is a weighted mean of the six scores | S1-dim vs S1-comp variants; never both; S2 is an audit, not ML |
| SYNDEPLOY-240 | `readiness_tier`, `assigned_wave` are gated rules on composite/scores | No tier/wave prediction claim; excluded from S1-dim inputs |
| SYNDEPLOY-240 | `sim_` outcomes are published functions of readiness + noise | S1 framed as function approximation vs a noise floor; sibling `sim_` columns banned as inputs |
| ADIV | Defect labels are planted by construction | Split by template family and mutation operator; blinded raters; rubric frozen before labelling |

General guards, all tasks:
- Identifiers (`event_id, site_id, record_id`) are never features.
- Preprocessing (imputation, scaling, encoding, target transforms) is
  fitted on training data only.
- Duplicate and near-duplicate check across splits before scoring; for
  ADIV, paraphrase-level duplicates count as duplicates.
- No row linkage across the three artifacts: ANDONLIFE events,
  SYNDEPLOY sites, and ADIV records share vocabulary (for example
  machining/fabrication archetype names) but describe different synthetic
  units with no join key. Joining them, or claiming cross-dataset
  transfer beyond a conceptual analogy, is banned.
- Generator knowledge must be declared: "generator read before modelling"
  vs "generator withheld" (A5). Using published generator parameters as
  features or priors is allowed only in a clearly labelled
  known-generator variant.
- Overlap with published papers: if a method or number already appears in
  a manuscript using these datasets, the benchmark run must cite that
  prior use so the same synthetic draw is not presented as independent
  confirmation twice.

## 6. Scoring rubric for a benchmark submission

Pass/fail gates (any failure caps the submission at "not acceptable",
regardless of points):
1. Synthetic label present on every table/figure; no real-world
   performance, adoption, or deployment claim.
2. No banned leakage input for the task (Section 5) and no deterministic
   rule presented as learned performance.
3. Test split untouched during tuning; test-evaluation count disclosed.
4. ADIV D3/D5 critical errors (safety zone error, unsafe close) reported,
   not averaged away; any D3 safety-critical error fails the entry.
5. No invented numbers: every score traceable to a logged run with data
   version, seeds, and code or exact procedure.

Points (100 total):
- Honest labelling and claim discipline: 20. Synthetic framing, generator
  knowledge declared, limits stated, no operational recommendation.
- Leakage and overlap control: 20. Banned inputs excluded, group/template
  splits respected, duplicate check done, deterministic relationships
  named.
- Split and seed reproducibility: 15. Split regime matches the task,
  repeats and all three seed types reported, data version or hash stated.
- Baselines: 15. Simplest baseline included and fitted correctly,
  pre-registered or nested tuning, entry-vs-baseline comparison stated
  plainly including when the entry loses.
- Metrics and uncertainty: 15. Primary metric matches the task, intervals
  across repeats, subgroup breakdowns required by the task, calibration
  where probabilities are output.
- Error analysis and limits: 10. Failure cases inspected, small-n or
  synthetic-shift caveats applied to the conclusions actually drawn.
- Artifact completeness: 5. Code or exact procedure, environment,
  corpus/generator version for ADIV, results table in the Section 7
  format.

Bands: 85-100 exemplary; 70-84 acceptable with stated caveats; 50-69
major revision; below 50 or any gate failure, not acceptable. The rubric
scores the submission's rigor, not the height of its metric; a modest
score honestly reported outranks a high score with leakage.

## 7. Reporting template (all cells TBD until run)

| Task | Variant | Split regime | Split seeds | Model seeds | Entry | Primary metric | Result | Interval | Simplest baseline result | Subgroups reported | Generator read? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | creation | A4b facility-group | TBD | TBD | TBD | MAE (resolve_minutes) | TBD - not run | TBD | TBD | category, trigger | TBD |
| A2 | creation | A4c temporal | fixed by month | TBD | TBD | AUPRC (prevalence stated) | TBD - not run | TBD | TBD | category, safety separate | TBD |
| S1 | S1-dim | repeated stratified 5-fold | TBD | TBD | TBD | MAE per sim_ target | TBD - not run | TBD | TBD | archetype | TBD |
| D2 | per-gate | template-family holdout | TBD | TBD | TBD | per-gate F1, false-pass rate | TBD - not run | TBD | TBD | defect class | n/a - rubric frozen date TBD |

Each completed row must add: dataset file name and hash or version,
corpus version for ADIV, test-evaluation count, and the synthetic label
from Section 0.

## 8. What this benchmark suite cannot show

- It cannot show that automated triggers, readiness scores, rollout
  waves, or ADIV gates improve any real operation; the outcomes are
  simulated or rubric-assigned.
- It cannot validate the generator parameters or readiness weights
  against reality; they are disclosed modeling choices and practitioner
  judgment, not fitted measurements.
- It cannot demonstrate ADIV adoption, deployment, or safety benefit;
  D1-D5 test record handling on synthetic records only.
- Fresh-seed replication cannot substitute for field data. The honest
  next evidence step for any of the three artifacts is independent use
  or independent data, reported as such when it exists and not before.
