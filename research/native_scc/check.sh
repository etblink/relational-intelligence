#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
logs="$(mkdir -p "$1"; cd "$1"; pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
exec > >(tee "$logs/verification.log") 2>&1
echo "RI_HEAD=$(git -C "$root" rev-parse HEAD)"
lean --version | tee "$logs/lean-version.txt"
grep -Eq 'version 4\.32\.2([ ,]|$)' "$logs/lean-version.txt"
test "$(git hash-object "$root/../native_witness/M1C.lean")" = 5da9ae4c7747468f49ab7fc2502b4d02d5d04b20
test "$(git hash-object "$root/../native_witness/M1CContract.lean")" = 11d158c7d7720a3bff5ad1e8b3daf714cc4dd04d
sha256sum "$root/M1D.lean" "$root/M1DContract.lean" "$root/check.sh" > "$logs/source-sha256.txt"
export LEAN_PATH="$work"
cp "$root/M1D.lean" "$root/M1DContract.lean" "$work/"
cd "$work"
lean -DwarningAsError=true -o M1D.olean M1D.lean
echo "M1D_BUILD_OK"
lean -DwarningAsError=true M1DContract.lean | tee "$logs/contract.log"
python3 - "$logs/contract.log" <<'PY'
import pathlib,re,sys
log = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
expected = {"RI.M1DContract."+x for x in (
 "observation_equivalence","exact_residue","empty_residue","unordered_coverage",
 "private_pair","deletion_minimal","direct_identification","unordered_identification",
 "realized_factorization","impossible_prediction","query_cannot_expand","empty_not_identified",
 "missing_pair","empty_diagonal","duplicate_ids","heterogeneous","nonminimum","baseline_obstruction")}
reports = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",log)
assert len(reports)==len(expected) and {n for n,_ in reports}==expected,reports
allowed={"propext","Classical.choice","Quot.sound"}
for n,b in reports:
    a={x.strip() for x in b.split(",") if x.strip()}
    assert a<=allowed,(n,a-allowed)
    print(f"AXIOMS_OK {n}: {sorted(a)}")
assert sum(l.strip().strip('"')=="M1D_CONTRACT_COMPLETE" for l in log.splitlines())==1
print("M1D_CHECKS_PASSED")
PY
