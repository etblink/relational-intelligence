#!/usr/bin/env bash
set -euo pipefail
# RI QSD-T1 R1; this is not LAB-0 and never accesses a candidate model.
# Usage: bash research/qsd/check.sh /absolute/path/to/pinned/qsd /absolute/path/to/logdir
root="$(cd "$(dirname "$0")/../.." && pwd)"
donor="$(cd "$1" && pwd)"
mkdir -p "$2"
logs="$(cd "$2" && pwd)"
pin=97bbd423779f41859f4a05fd47658cad5cb86269
consumer="$root/research/qsd/ClosureConsumer.lean"

exec > >(tee "$logs/qualification.log") 2>&1
echo "RI_HEAD=$(git -C "$root" rev-parse HEAD)"
echo "QSD_HEAD=$(git -C "$donor" rev-parse HEAD)"
test "$(git -C "$donor" rev-parse HEAD)" = "$pin"
git -C "$donor" diff --exit-code HEAD --
test "$(cat "$donor/lean/lean-toolchain")" = "leanprover/lean4:v4.32.2"
lean --version | tee "$logs/lean-version.txt"
grep -Eq 'version 4\.32\.2([ ,]|$)' "$logs/lean-version.txt"
sha256sum "$consumer" "$donor/lean/QSD.lean" "$donor"/lean/QSD/*.lean \
  > "$logs/source-sha256.txt"

# Compile all roots directly, in dependency order. No Lake hooks or external dependencies.
export LEAN_PATH="$donor/lean"
(
  cd "$donor/lean"
  for module in QSD/Carriers QSD/EpochI QSD/EpochII QSD/ExtensionCalculus QSD/Weave QSD; do
    echo "BUILD_START $module"
    lean -DwarningAsError=true -o "$module.olean" "$module.lean"
    echo "BUILD_OK $module"
  done
)
cd "$root"
lean -DwarningAsError=true "$consumer" | tee "$logs/consumer.log"
python3 - "$consumer" "$logs/consumer.log" <<'PY'
import pathlib, re, sys
source, log = (pathlib.Path(p).read_text(encoding="utf-8") for p in sys.argv[1:])
expected = re.findall(r"(?m)^#print axioms ([A-Za-z0-9_.]+)$", source)
assert len(expected) == 17 and len(set(expected)) == 17, expected
reports = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])", log)
assert len(reports) == len(expected), reports
assert {n for n, _ in reports} == set(expected), reports
allowed = {"propext", "Classical.choice", "Quot.sound"}
for name, body in reports:
    axioms = {a.strip() for a in body.split(",") if a.strip()}
    assert axioms <= allowed, (name, axioms - allowed)
    print(f"AXIOMS_OK {name}: {sorted(axioms)}")
assert sum(line.strip().strip('"') == "QSD_T1_R1_CONSUMER_COMPLETE"
           for line in log.splitlines()) == 1, "missing/duplicate sentinel"
print("QSD_T1_R1_CHECKS_PASSED")
PY

# QSD-T2: separate independent consumer; retain every T1 check above.
consumer2="$root/research/qsd_t2/WitnessConsumer.lean"
sha256sum "$consumer2" >> "$logs/source-sha256.txt"
lean -DwarningAsError=true "$consumer2" | tee "$logs/witness-consumer.log"
python3 - "$consumer2" "$logs/witness-consumer.log" <<'PY'
import pathlib, re, sys
source, log = (pathlib.Path(p).read_text(encoding="utf-8") for p in sys.argv[1:])
expected = {
    "RI.QSDWitness." + n for n in (
        "reference_sound", "coverage_iff_relative_complete",
        "coverage_iff_residue_empty", "residue_pair_iff",
        "deletion_failure_iff_private", "deletion_minimal_iff_private",
        "target_identification_iff_coverage", "anchor_not_pairwise_control",
        "empty_and_diagonal_control", "duplicate_witness_control",
    )
}
declared = re.findall(r"(?m)^#print axioms ([A-Za-z0-9_.]+)$", source)
assert len(declared) == len(expected) and set(declared) == expected, declared
reports = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])", log)
assert len(reports) == len(expected), reports
assert {n for n, _ in reports} == expected, reports
allowed = {"propext", "Classical.choice", "Quot.sound"}
for name, body in reports:
    axioms = {a.strip() for a in body.split(",") if a.strip()}
    assert axioms <= allowed, (name, axioms - allowed)
    print(f"AXIOMS_OK {name}: {sorted(axioms)}")
assert sum(line.strip().strip('"') == "QSD_T2_R1_CONSUMER_COMPLETE"
           for line in log.splitlines()) == 1, "missing/duplicate sentinel"
print("QSD_T2_R1_CHECKS_PASSED")
PY
