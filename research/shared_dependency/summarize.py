"""Applies the rules fixed in section 6 of the plan to the recorded outcomes. Reads outcomes.jsonl, elsewhere.jsonl, callers.json; writes summary.json."""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cases import CASES
load = lambda f: [json.loads(l) for l in open(os.path.join(HERE, f))]
R, E, H = load("outcomes.jsonl"), load("elsewhere.jsonl"), {c["id"] for c in json.load(open(os.path.join(HERE, "callers.json")))}
assert len({r["id"] for r in R}) == len(R) == 661 and not any(r["outcome"] == "harness error" for r in R + E)
def label(r):          # corrected: an objection raised on purpose by the check (ValueError through its own test helper) is an objection
    return "check objected" if r["id"] in H else r["outcome"]
caught = {}
for e in E:
    if e["outcome"].startswith("check"): caught.setdefault(e["id"], []).append(e["case"])
silent = [r for r in R if r["outcome"] == "silent"]; gate = [r for r in silent if r["id"] not in caught]
def study(c): return os.path.dirname([s for s in CASES[c][1] if s[0] in "SB"][0][2])
def sides(lab):
    S = sorted({r["case"] for r in gate}); n = collections.Counter(r["case"] for r in R if lab(r) == "check objected")
    N = sorted(c for c in CASES if c not in S and n[c] >= 5); return S, N, sorted(c for c in CASES if c not in S + N)
out = dict(faults=len(R), as_recorded=collections.Counter(r["outcome"] for r in R), corrected=collections.Counter(map(label, R)),
           study_stopped=sum(r["outcome"].startswith("study") for r in R), study_stopped_by_own_test=sum(r["outcome"].startswith("study") and (": raise " in r["line"] or ": assert " in r["line"]) for r in R),
           silent=len(silent), caught_elsewhere=caught, silent_for_gate=[r["id"] for r in gate])
for k, lab in (("as_recorded", lambda r: r["outcome"]), ("corrected", label), ("any_stop_in_check", lambda r: "check objected" if r["outcome"].startswith("check") else r["outcome"])):
    S, N, U = sides(lab); st = {study(c) for c in S + N}
    out["gate_" + k] = dict(with_silent=S, with_none=N, undecided=U, studies=len(st), passes=len(S) >= 15 and len(N) >= 15 and len(st) >= 8)
out["silent_on_rerun_in_another_case"] = sorted({e["case"] for e in E if e["outcome"] == "silent"} - {r["case"] for r in gate})
json.dump(out, open(os.path.join(HERE, "summary.json"), "w"), indent=1)
for k, v in out.items(): print(k, {a: (len(b) if isinstance(b, list) else b) for a, b in v.items()} if k.startswith("gate") else v)
print(out["gate_corrected"])
