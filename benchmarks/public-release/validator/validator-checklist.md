# ADIV validator checklist (for reusers + independent replicators)

Repo https://github.com/tejaa92/multi-site-decision-governance
v0.1.1 DOI 10.5281/zenodo.25316555, Apache-2.0. Synthetic examples only;
no deployment/adoption claimed.

## Before running
- [ ] Clone/tag exact version; record commit + DOI version used
- [ ] Python standard library only - no installs needed for validate.py
- [ ] Keep real site names, thresholds, incident data OUT of shared files

## Run
- [ ] Validate shipped synthetic examples (expect pass)
- [ ] Validate your own record(s) (one or more files)
- [ ] Run test suite (tests/test_validate.py; pytest if installed)
- [ ] Adversarial checks: remove approver, expire time limit, safety-
      relevant + autonomous zone, implementation deviation unrecorded,
      verification failure marked closed - each must error or stay
      visibly failed, never silently pass/auto-approve

## Interpret honestly
- [ ] Structural validity != authority was real / evidence truthful /
      recommendation safe - state this in any write-up
- [ ] Failed/pending gates are valid reviewable records; report as found
- [ ] Human stop named; expiry escalates to human; safety decisions
      human-approved or blocked - verify all three on your record

## Report a replication
Version DOI + commit, commands run, pass/fail counts, every failure
verbatim, OS/Python version, what you changed. Negative findings are
publishable results. Cite software DOI; no citation was requested.
