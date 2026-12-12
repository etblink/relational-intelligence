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
test "$(git hash-object "$root/../native_depth/M1B.lean")" = 39a8eb4480d451775105f361b3f69ccf8e1024ea
test "$(git hash-object "$root/../native_closure/M1AContract.lean")" = 1079817ecbf8212edf6864ad9250196f9a9b6a3c
test "$(git hash-object "$root/../native_depth/M1BContract.lean")" = fa37d994477338854715a8f0d48c397f0a89add1
sha256sum "$root/../native_closure/M1A.lean" "$root/../native_depth/M1B.lean" "$root/M1C.lean" "$root/M1CContract.lean" "$root/check.sh" > "$logs/source-sha256.txt"
export LEAN_PATH="$work"
cp "$root/../native_closure/M1A.lean" "$root/../native_depth/M1B.lean" "$root/M1C.lean" "$root/M1CContract.lean" "$work/"
cd "$work"
lean -DwarningAsError=true -o M1A.olean M1A.lean
lean -DwarningAsError=true -o M1B.olean M1B.lean
lean -DwarningAsError=true -o M1C.olean M1C.lean
echo "M1C_BUILD_OK"
lean -DwarningAsError=true M1CContract.lean | tee "$logs/contract.log"
python3 - "$logs/contract.log" <<'PY'
import pathlib,re,sys
log = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
expected = {"RI.M1CContract."+x for x in (
 "exact_previous_layer","exact_enumeration","existence","excludes_seeds",
 "excludes_unreached","retains_parallel","strict_dependency","acyclic",
 "layer_equivariance","rank_equivariance","closure_equivariance",
 "witness_equivariance","complete_family_image","both_parallel",
 "swap_symmetry","impossible_singleton","later_edge_retained_in_input",
 "membership_does_not_recover_witnesses")}
reports = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",log)
assert len(reports)==len(expected) and {n for n,_ in reports}==expected,reports
allowed={"propext","Classical.choice","Quot.sound"}
for n,b in reports:
    a={x.strip() for x in b.split(",") if x.strip()}
    assert a<=allowed,(n,a-allowed)
    print(f"AXIOMS_OK {n}: {sorted(a)}")
assert sum(l.strip().strip('"')=="M1C_CONTRACT_COMPLETE" for l in log.splitlines())==1
print("M1C_CHECKS_PASSED")
PY
