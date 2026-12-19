# Release checklist - companion reuse pack (maintainer, not citable)

Prepared 2026-12-19. Status: prep package only. Nothing in this folder
has been published, pushed, or deposited by this preparation step.

## Decision: repository-only (recommended) vs new Zenodo version

Recommendation: **repository-only first.** This pack documents and
benchmarks three artifacts that already have concept DOIs
(ANDONLIFE-6000 10.5281/zenodo.23649336, SYNDEPLOY-240
10.5281/zenodo.23648011, ADIV 10.5281/zenodo.25316554). Cards,
benchmark definitions, seeded baselines, and examples are companion
documentation, not a distinct dataset or software contribution, so
**no new DOI and no new Zenodo record** should be minted for this pack
as it stands. Minting one would duplicate the existing concept DOIs
without a distinct contribution and split citations.

Choose a new Zenodo **version** (under an existing concept DOI, never a
new concept) only when the underlying artifact itself changes, for
example:
- ADIV: D1-D5 synthetic corpus + frozen rubric shipped in the toolkit
  repo, or schema/validator changes -> new toolkit release (e.g.
  v0.2.0), GitHub release triggers Zenodo version under concept
  10.5281/zenodo.25316554.
- A dataset: regenerated/extended data, corrected fields, or added
  files that change the data -> new version under that dataset's
  concept DOI, with changelog and new version DOI cited thereafter.
- A genuinely distinct output (descriptor paper, protocol, distinct
  dataset) gets its own record only on its own contribution, with
  related identifiers linking it to these concept DOIs.

## Before any publish action (parent/maintainer)

- [ ] Confirm licence for the new companion documents/code in this
      pack (suggested: CC BY 4.0 for cards/docs, MIT for
      run_baselines.py / validate_examples.py / example script).
      Underlying artifact licences are unchanged (see README table).
      Do not publish until the licence line is added deliberately.
- [ ] Fix known live-site metadata conflicts first (ADIV expansion,
      ADIV licence, ADIV/SYNDEPLOY abstracts, SYNDEPLOY date) so the
      public pages match the cards in this pack; re-fetch and diff.
- [ ] Validate examples/adiv-failed-gate-record.json against the ADIV
      repo schema/decision-record.schema.json with tools/validate.py.
      Until it passes, keep its "field names illustrative" warning, or
      regenerate it from the shipped synthetic examples.
- [ ] Decide placement: ADIV repo (cards/benchmarks/examples folders)
      vs publications site vs a companion folder linked from all three
      artifact pages. One canonical home; link, do not copy, elsewhere.
- [ ] Confirm no internal references remain (search: hidden_files,
      EB-1A, parent, tap) and no adoption/deployment/effectiveness
      claim anywhere. Synthetic label on README, cards, leaderboard.
- [ ] Re-run validator/validate_examples.py and
      benchmarks/run_baselines.py against the deposited CSVs; confirm
      outputs match benchmark-baseline-results.json and input hashes.
- [ ] Regenerate checksums.sha256 after any edit; verify with
      `sha256sum -c checksums.sha256`.

## Publish steps if repository-only (parent action)

1. Copy pack contents (minus this checklist) into the chosen repo
   location; keep CITATION.cff at the ADIV repo root.
2. Commit with a message naming it companion documentation; no version
   tag bump and no GitHub release (a release would trigger a Zenodo
   version DOI - only do that under the distinct-change rule above).
3. Link the pack from the publications pages for all three artifacts;
   add related-identifier links only where the target record supports
   them without a new version.
4. Record receipts: commit hash, URLs, date. Downloads/forks/stars are
   tracked separately and are never reported as citations or adoption.

## Publish steps if a distinct change later justifies a new version

1. Ship the change in the artifact repo; update its card, changelog,
   CITATION.cff version/date, and this pack's version-DOI pins.
2. Tag and create the GitHub release; confirm Zenodo archives it as a
   new version under the existing concept DOI (check concept DOI
   unchanged, new version DOI issued).
3. Update README table, publications.bib, leaderboard rows (new rows,
   never overwrite), checksums; re-run validators.
4. Record receipts: tag, release URL, new version DOI, concept DOI
   confirmation.

## Corrections applied while assembling this pack (2026-12-19)

- benchmarks.json / dataset-benchmark-tasks.md: status updated from
  "design specification only, nothing run" to seeded self baselines
  for A1/A2/S1/S2 run 2026-12-19; all other tasks still not run.
- dataset-benchmark-tasks.md: stale "SYNDEPLOY not yet deposited, do
  not cite a DOI" replaced with its verified version/concept DOIs.
- Cards: internal source paths replaced with pack-relative paths;
  internal licence-error note removed (Apache-2.0 stated plainly).
- benchmark-baseline-results.json: absolute local paths in hashes
  replaced with file basenames; run date, self classification, and
  artifact version DOIs added. Numbers unchanged.
- run_baselines.py: rewritten portable (CSV paths as arguments, no
  local absolute paths, prints JSON, writes only on --out). Seeds
  unchanged. One logic correction: AUPRC now groups ties by score
  threshold. The originally logged A2 category-rate AUPRC (0.6013)
  came from per-item ordering inside ties, which inflates the score
  and does not reproduce under correct tie handling; corrected value
  0.4137 (constant AUPRC 0.2974 = prevalence, unchanged). Corrected
  value propagated to results JSON, leaderboard, card, README, and
  example script. All other baseline numbers reproduce exactly,
  including input CSV hashes.
