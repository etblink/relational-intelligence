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
sha256sum "$root/M1A.lean" "$root/M1AContract.lean" "$root/check.sh" > "$logs/source-sha256.txt"
export LEAN_PATH="$work"
cp "$root/M1A.lean" "$root/M1AContract.lean" "$work/"
cd "$work"
lean -DwarningAsError=true -o M1A.olean M1A.lean
echo "M1A_BUILD_OK"
lean -DwarningAsError=true M1AContract.lean | tee "$logs/contract.log"
python3 - "$logs/contract.log" <<'PY'
import pathlib,re,sys
log = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
expected = {"RI.M1AContract."+x for x in (
 "reflection","inflationary","monotone","finite_bound","seed_count",
 "least_closed","intersection","idempotent","fixed_round_control","empty_control")}
reports = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",log)
assert len(reports)==len(expected) and {n for n,_ in reports}==expected,reports
allowed={"propext","Classical.choice","Quot.sound"}
for n,b in reports:
    a={x.strip() for x in b.split(",") if x.strip()}
    assert a<=allowed,(n,a-allowed)
    print(f"AXIOMS_OK {n}: {sorted(a)}")
assert sum(l.strip().strip('"')=="M1A_CONTRACT_COMPLETE" for l in log.splitlines())==1
print("M1A_CHECKS_PASSED")
PY
