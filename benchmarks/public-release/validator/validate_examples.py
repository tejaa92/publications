"""Structural validation of this companion pack. Standard library only.

Checks: JSON/CSV files parse; synthetic notices and concept/version DOIs
are present where required; the synthetic ADIV example keeps its failed
Verification gate failed (never silently passed or auto-approved);
leaderboard rows carry the synthetic label and a classification.
This does NOT replace the ADIV toolkit's own tools/validate.py schema
validation of decision records.

Usage: python3 validate_examples.py [pack_root]   (default: parent dir)
Exit code 0 = all checks pass.
"""
import csv, json, pathlib, sys

root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
failures = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" - {detail}" if detail and not ok else ""))
    if not ok: failures.append(name)

# JSON files parse
parsed = {}
for rel in ["benchmarks/benchmarks.json", "benchmarks/benchmark-baseline-results.json",
            "examples/adiv-failed-gate-record.json"]:
    try:
        parsed[rel] = json.loads((root / rel).read_text()); check(f"json parses: {rel}", True)
    except Exception as e:
        check(f"json parses: {rel}", False, str(e))

# Benchmark spec: 16 tasks, synthetic label, only A1/A2/S1/S2 marked run
spec = parsed.get("benchmarks/benchmarks.json", {})
tasks = spec.get("tasks", [])
check("benchmarks.json has 16 tasks", len(tasks) == 16, f"got {len(tasks)}")
check("benchmarks.json required synthetic label",
      "generator/rubric recovery only" in spec.get("required_label", ""))
run_ids = sorted(t["task_id"] for t in tasks if "baseline_run" in t.get("status", ""))
check("only A1/A2/S1/S2 marked baseline-run", run_ids == ["A1", "A2", "S1", "S2"], str(run_ids))

# Baseline results carry label + version DOIs
res = parsed.get("benchmarks/benchmark-baseline-results.json", {})
check("baseline results synthetic label", "not real-world performance" in res.get("label", ""))
check("baseline results version DOIs",
      res.get("artifact_version_dois", {}).get("ANDONLIFE-6000") == "10.5281/zenodo.25312430"
      and res.get("artifact_version_dois", {}).get("SYNDEPLOY-240") == "10.5281/zenodo.23648012")

# ADIV example: synthetic notice, failed gate stays failed, human stop named
ex = parsed.get("examples/adiv-failed-gate-record.json", {})
check("ADIV example synthetic notice", "synthetic" in ex.get("synthetic_notice", "").lower())
check("ADIV example no-adoption claim in notice",
      "no deployment, adoption" in ex.get("synthetic_notice", ""))
check("ADIV example verification gate failed",
      ex.get("gates", {}).get("verification", {}).get("status") == "failed")
check("ADIV example human stop named", bool(ex.get("human_stop")))

# Leaderboard CSV: parses, every row labelled + classified
try:
    rows = list(csv.DictReader(open(root / "benchmarks/benchmark-leaderboard.csv", newline="")))
    check("leaderboard csv parses with rows", len(rows) >= 7, f"got {len(rows)}")
    check("leaderboard every row synthetic-labelled",
          all("synthetic" in r.get("label", "") for r in rows))
    check("leaderboard every row classified",
          all(r.get("classification") in ("self", "independent", "coauthor") for r in rows))
except Exception as e:
    check("leaderboard csv parses", False, str(e))

# README + cards: concept DOIs, synthetic, no adoption claim
readme = (root / "README.md").read_text()
for doi in ["10.5281/zenodo.23649336", "10.5281/zenodo.23648011", "10.5281/zenodo.25316554"]:
    check(f"README cites concept DOI {doi}", doi in readme)
check("README synthetic + no adoption", "fully synthetic" in readme
      and "No deployment or adoption is claimed" in readme)
for card in ["cards/ANDONLIFE-6000-card.md", "cards/SYNDEPLOY-240-card.md",
             "cards/ADIV-software-card.md"]:
    text = (root / card).read_text()
    check(f"{card} synthetic/no-adoption wording",
          "synthetic" in text.lower() and "adoption" in text.lower())

# No internal references anywhere in the pack
bad = []
for p in root.rglob("*"):
    if p.is_file() and p.name not in ("RELEASE-CHECKLIST.md", "checksums.sha256",
                                      "validate_examples.py"):
        t = p.read_text(errors="ignore")
        for token in ["hidden_files", "EB-1A", "citation-team", "citation-growth"]:
            if token in t: bad.append(f"{p.relative_to(root)}:{token}")
check("no internal references in public files", not bad, "; ".join(bad))

print(f"\n{len(failures)} failure(s)" if failures else "\nAll checks passed.")
sys.exit(1 if failures else 0)
