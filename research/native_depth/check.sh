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
test "$(git hash-object "$root/../native_closure/M1A.lean")" = 93f7a83cec6609a43760a669b5a883b2034411ec
test "$(git hash-object "$root/../native_closure/M1AContract.lean")" = 1079817ecbf8212edf6864ad9250196f9a9b6a3c
sha256sum "$root/../native_closure/M1A.lean" "$root/M1B.lean" "$root/M1BContract.lean" "$root/check.sh" > "$logs/source-sha256.txt"
export LEAN_PATH="$work"
cp "$root/../native_closure/M1A.lean" "$root/M1B.lean" "$root/M1BContract.lean" "$work/"
cd "$work"
lean -DwarningAsError=true -o M1A.olean M1A.lean
lean -DwarningAsError=true -o M1B.olean M1B.lean
echo "M1B_BUILD_OK"
lean -DwarningAsError=true M1BContract.lean | tee "$logs/contract.log"
python3 - "$logs/contract.log" <<'PY'
import pathlib,re,sys
log = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
expected = {"RI.M1BContract."+x for x in (
 "depth_iff","layer_inclusion","first_rank_exists","first_rank_unique",
 "seed_iff_rank_zero","minimum_depth","closed_iff_derivable","closed_iff_bounded_rank",
 "earliest_edge","unfounded_all_rounds","unfounded_closed","cycle_no_entry",
 "cycle_seed_entry","empty_premise_entry","empty_type")}
reports = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",log)
assert len(reports)==len(expected) and {n for n,_ in reports}==expected,reports
allowed={"propext","Classical.choice","Quot.sound"}
for n,b in reports:
    a={x.strip() for x in b.split(",") if x.strip()}
    assert a<=allowed,(n,a-allowed)
    print(f"AXIOMS_OK {n}: {sorted(a)}")
assert sum(l.strip().strip('"')=="M1B_CONTRACT_COMPLETE" for l in log.splitlines())==1
print("M1B_CHECKS_PASSED")
PY
