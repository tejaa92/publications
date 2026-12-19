# Worked reuse examples (all synthetic, no new metrics)

Each example is a teaching/replication scaffold. Numbers quoted are only
the already-run baselines in benchmark-baseline-results.json, labelled
synthetic generator recovery. No example claims real-world performance,
deployment, or adoption.

1. andonlife-temporal-baseline.py - reproduce A1/A2 temporal split
   (train months 1-8, test 11-12; months 9-10 gap) with median baselines.
   Leakage guard: ack/close/downtime/escalated are post-detection fields;
   never use them to predict resolve/escalation at detection time.
2. syndeploy-wave-exercise.md - recompute composite/tier, check 0/240
   mismatches, then re-sequence waves under a stated capacity constraint
   and report which sites move and why (gate vs composite).
3. adiv-failed-gate-record.json - synthetic decision record where
   Verification FAILS and stays visible; structurally complete,
   governance-honest. Pair with validator-checklist.md.
   Field names are illustrative pending schema check against repo
   schema/decision-record.schema.json before public posting - do not
   publish as schema-valid until validate.py passes on it.

Classroom use: students choose artifact for substance; citation follows
normal scholarly practice for the DOI version used. No citation is
requested as a condition of use, in any example, ever.
