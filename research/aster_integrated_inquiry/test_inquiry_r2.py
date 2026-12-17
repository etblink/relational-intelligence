"""Focused R2 interface checks, using unchanged R1 worlds and evaluator in repo."""
import json
from demo import PARTS, PAIRS, worlds, decision
from inquiry_r2 import parameterized_worlds, replay, inspect, audit_pairs


def run(full=False):
    target = lambda w: decision("now", w[2])["Fold"]
    for n in range(32):
        for xyz in ("000", "001"):
            r = f"{n:05b}"
            assert parameterized_worlds(PARTS, r, xyz, 1) == worlds(r, xyz)
    narrow = worlds("11000", "000")
    broad = parameterized_worlds(PARTS, "11000", "000", 2)
    first = {(0, 1): False}
    f1 = inspect(narrow, first, (), target)
    f2 = inspect(broad, first, (), target)
    assert f1["status"] == "determined" and f1["values"] == ("S",)
    assert f2["status"] == "unresolved" and f2["values"] == ("G", "S")
    twin = (0, 1, 2, 2, 2)
    all_twin = {p: twin[p[0]] == twin[p[1]] for p in PAIRS}
    assert inspect(broad, all_twin, (), target)["values"] == ("G", "S")
    audit = audit_pairs(narrow, broad, first, (), target)
    assert ((2, 3), True) in audit
    f4 = inspect(narrow, {**first, (2, 3): False}, (), target)
    assert f4["status"] == "contract_incompatible" and f4["values"] == ()
    assert inspect(narrow, {**first, (2, 3): True}, (), target)["values"] == ("S",)
    f3 = inspect(narrow, {(0, 1): True}, (), target)
    assert f3["reason"] == "unattainable_with_access"
    assert inspect(narrow, {}, [(0, 1)], target)["reason"] == "unattainable_with_access"
    initial = worlds("11111", "000")
    before = inspect(initial, {}, (), target)
    lost = inspect(initial, {}, [before["pair"]], target)
    assert lost["pair"] is not None and lost["pair"] != before["pair"]
    acquired = inspect(initial, {lost["pair"]: False}, [before["pair"]], target)
    assert acquired["values"] == ("S",)
    noaccess = inspect(initial, {}, PAIRS, target)
    assert noaccess["reason"] == "unattainable_with_access"
    restored = inspect(initial, {before["pair"]: False}, (), target)
    assert restored["values"] == ("S",)
    # A supplied bad origin reply still fools the one-fault model; R2 is not an oracle.
    f5 = restored
    assert f5["status"] == "determined"
    gap = inspect(initial, {}, (), lambda w: decision("withdraw_count", w[2])["Fold"])
    assert gap["values"] == ("G",) and gap["pair"] is None
    # Reference: a pair of opposite-target worlds collides on an access mask
    # exactly when their full reply masks agree after restriction.
    comparisons = 0
    for ws in (narrow, initial, replay(narrow, first), replay(narrow, {(0, 1): True})):
        coded = [(sum((w[0][p[0]] == w[0][p[1]]) << i for i, p in enumerate(PAIRS)),
                  target(w)) for w in ws]
        vals = {v for _, v in coded}
        masks = (m for m in range(1 << len(PAIRS))
                 if full or min(m.bit_count(), len(PAIRS) - m.bit_count()) <= 2)
        for mask in masks:
            unavailable = tuple(p for i, p in enumerate(PAIRS) if not (mask >> i & 1))
            actual = inspect(ws, {}, unavailable, target)
            sets = [{c & mask for c, v in coded if v == t} for t in sorted(vals)]
            attainable = any(any(sum(s in other for other in sets) == 1 for s in group)
                             for group in sets)
            assert (actual["reason"] == "query_possible") == (len(vals) > 1 and attainable)
            comparisons += 1
    return {"k1_R1_world_comparisons": 64, "restricted_access_comparisons": comparisons,
            "F1": f1, "F2_broader": f2, "F3": f3, "F4": f4,
            "F5_false_reply_not_fixed": f5, "audit_candidates": audit,
            "first": before, "lost": lost, "acquired": acquired, "unavailable": noaccess,
            "restored": restored, "irrelevant": gap}


if __name__ == "__main__":
    import sys
    print(json.dumps(run(full="--full" in sys.argv), sort_keys=True, indent=2))
