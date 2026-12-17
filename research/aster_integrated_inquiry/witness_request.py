"""Generate a target-context calibration request from the existing Aster truth table."""
import json
from itertools import product, combinations
from demo import PARTS, PAIRS, decision
from inquiry_r2 import parameterized_worlds, replay

QUESTIONS = tuple(product(("pleat", "selvedge"), (0, 1), (0, 1)))


def response(profile, question):
    # QXYZ contract: pleat/even, selvedge/even, selvedge/mirror, pleat/mirror.
    term, even, mirror = question
    if even == mirror:
        return even
    return int(profile[{
        ("pleat", 1, 0): 0, ("selvedge", 1, 0): 1,
        ("selvedge", 0, 1): 2, ("pleat", 0, 1): 3,
    }[question]])


def target(w, stage):
    return decision(stage, w[2])["Fold"]


def generate(ws, xyz, stage):
    defects = [(a, b) for a, b in combinations(ws, 2)
               if target(a, stage) != target(b, stage)]
    candidates = []
    for q in QUESTIONS:
        separated = sum(response(str(a[2])+xyz, q) != response(str(b[2])+xyz, q)
                        for a, b in defects)
        candidates.append({"question": q, "separated": separated,
                           "possible_replies": sorted({response(str(w[2])+xyz, q) for w in ws})})
    return {"defects": len(defects), "candidates": candidates,
            "complete_requests": [c["question"] for c in candidates
                                  if defects and c["separated"] == len(defects)]}


def summarize(ws, stage):
    return {"Fold": sorted({target(w, stage) for w in ws}),
            "link": sorted({w[1] for w in ws}), "worlds": len(ws)}


def run():
    p = (0, 1, 2, 2, 2)
    replies = {ij: p[ij[0]] == p[ij[1]] for ij in PAIRS}
    broad = replay(parameterized_worlds(PARTS, "11000", "000", 2), replies)
    narrow = replay(parameterized_worlds(PARTS, "11000", "000", 1), replies)
    g = generate(broad, "000", "now")
    assert g["complete_requests"] == [("pleat", 1, 0)]
    request = g["complete_requests"][0]
    conditional = {}
    for b in (0, 1):
        c = tuple(w for w in broad if response(str(w[2])+"000", request) == b)
        n = tuple(w for w in narrow if response(str(w[2])+"000", request) == b)
        conditional[str(b)] = {"broader": summarize(c, "now"), "one_fault": summarize(n, "now")}
    assert conditional["0"]["broader"]["Fold"] == ["S"]
    assert conditional["0"]["broader"]["link"] == [0, 1]
    assert conditional["1"]["broader"]["Fold"] == ["G"]
    assert conditional["1"]["one_fault"]["worlds"] == 0
    # No context bridge: the calibration profile is unrestricted and unrelated.
    other = tuple(f"{n:04b}" for n in range(16))
    unbound = {str(b): summarize(tuple(w for w in broad if any(
        response(profile, request) == b for profile in other)), "now") for b in (0, 1)}
    assert all(s["Fold"] == ["G", "S"] for s in unbound.values())
    withdrawn = generate(broad, "000", "withdraw_count")
    assert withdrawn["defects"] == 0 and not withdrawn["complete_requests"]
    # Verify response indexing against an explicit independent-in-form literal table.
    checks = 0
    for profile in other:
        q, x, y, z = map(int, profile)
        expected = {(0,0): (0,0), (0,1): (z,y), (1,0): (q,x), (1,1): (1,1)}
        for term, e, m in QUESTIONS:
            assert response(profile, (term,e,m)) == expected[e,m][term == "selvedge"]
            checks += 1
    return {"initial": summarize(broad,"now"), "generated": g, "conditional": conditional,
            "no_context_bridge": unbound, "unavailable": summarize(broad,"now"),
            "withdrawn_count": summarize(broad,"withdraw_count"), "table_checks": checks}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
