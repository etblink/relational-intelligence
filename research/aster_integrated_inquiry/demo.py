"""Small Aster composition: existing archive evaluator, context and origin inquiry."""
from itertools import combinations, product
from functools import lru_cache
from pathlib import Path
import sys
import json

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "archive_revision"))
from prototype import load, snapshot, evaluate, Reading

ARCHIVE = load()
PAIRS = tuple(combinations(range(5), 2))
STAGES = ("now", "withdraw_scan", "replace_scan", "withdraw_count")


def partitions(p=(0,)):
    if len(p) == 5:
        yield p
    else:
        for j in range(max(p) + 2):
            yield from partitions(p + (j,))


PARTS = tuple(partitions())
# Reference generates equivalence classes from arbitrary label assignments.
REF_PARTS = {tuple(a.index(x) for x in a) for a in product(range(5), repeat=5)}


class FoldProjection:
    def __init__(self, q):
        self.q = q

    def decode(self, row):
        if row["id"] == "W2":
            return ("mirror" if self.q == 0 else "unspecified", row["origin"])
        return row["term"], row["origin"]


@lru_cache(None)
def decision(stage, q):
    rows = snapshot(ARCHIVE, "...+", stage)
    fold = evaluate(rows, FoldProjection(q), {"Fold": ARCHIVE["proposals"]["Fold"]})["Fold"]
    geom = {k: v for k, v in rows.items() if v["origin"] in ("scan", "count")}
    ring = evaluate(geom, Reading((), (), False), {"Ring": ARCHIVE["proposals"]["Ring"]})["Ring"]
    return {"Fold": fold.status, "geometry_only_Ring": ring.status,
            "support": sorted(fold.support), "opposition": sorted(fold.opposition),
            "active": sorted(rows), "ring_support": sorted(ring.support),
            "ring_opposition": sorted(ring.opposition)}


def worlds(reports, xyz):
    out = []
    for p in PARTS:
        if any(p[i] == p[j] and reports[i] != reports[j] for i, j in PAIRS):
            continue
        for link in (0, 1):
            if len({p[i] for i, b in enumerate(reports) if int(b) != link}) > 1:
                continue
            if link and xyz != "000":
                continue
            for q in ((0,) if link else (0, 1)):
                out.append((p, link, q))
    return tuple(out)


def values(ws, stage, target):
    return tuple(sorted({w[1] if target == "link" else decision(stage, w[2])["Fold"] for w in ws}))


def refine(ws, pair, reply):
    i, j = pair
    return tuple(w for w in ws if (w[0][i] == w[0][j]) == reply)


def terminal(ws, stage, target):
    if len(values(ws, stage, target)) <= 1:
        return True
    return all(len(values(tuple(z for z in ws if z[0] == p), stage, target)) > 1
               for p in {w[0] for w in ws})


def choose(ws, stage, target):
    if terminal(ws, stage, target):
        return None
    choices = []
    for pair in PAIRS:
        a, b = (refine(ws, pair, reply) for reply in (False, True))
        if a and b:
            gain = sum(len(x) for x in (a, b) if len(values(x, stage, target)) == 1)
            choices.append((-gain, pair))
    return min(choices)[1] if choices else None


def reference(reports, xyz, stage, replies):
    out = set()
    for p in REF_PARTS:
        if any(p[i] == p[j] and reports[i] != reports[j] for i, j in PAIRS):
            continue
        if any((p[i] == p[j]) != b for (i, j), b in replies):
            continue
        for l in (0, 1):
            if sum(1 for g in set(p) if any(p[i] == g and int(reports[i]) != l
                                           for i in range(5))) > 1:
                continue
            if l == 1 and xyz != "000":
                continue
            for q in (0, 1):
                if l == 1 and q == 1:
                    continue
                out.add((l, q, "S" if stage != "withdraw_count" and q == 0 else "G"))
    return out


def audit(ws, reports, xyz, stage, replies):
    actual = {(l, q, decision(stage, q)["Fold"]) for _, l, q in ws}
    assert actual == reference(reports, xyz, stage, replies)
    expected_ring = {"now": "O", "withdraw_scan": "G",
                     "replace_scan": "S", "withdraw_count": "O"}[stage]
    assert all(decision(stage, q)["geometry_only_Ring"] == expected_ring for _, _, q in ws)


# Hidden partition, link and Q are driver-only fields.
CASES = (
    ("verified_old", "11111", "000", "now", (0, 1, 2, 3, 4), 1, 0, True),
    ("false_majority", "11100", "000", "now", (0, 0, 0, 1, 2), 0, 1, True),
    ("shared_origin", "11111", "000", "now", (0, 0, 0, 0, 0), 0, 1, True),
    ("companion_excludes_old", "00000", "001", "now", (0, 1, 2, 3, 4), 0, 0, True),
    ("count_withdrawn", "11111", "000", "withdraw_count", (0, 1, 2, 3, 4), 1, 0, True),
    ("scan_replaced", "11111", "000", "replace_scan", (0, 1, 2, 3, 4), 1, 0, True),
    ("access_unavailable", "11111", "000", "now", (0, 1, 2, 3, 4), 1, 0, False),
)


def run():
    assert len(PARTS) == len(REF_PARTS) == 52
    traces, audits = [], 0
    for name, reports, xyz, stage, p, link, q, access in CASES:
        initial = worlds(reports, xyz)
        full = tuple(w for w in initial if w[0] == p)
        truth = (p, link, q)
        assert truth in initial
        for method in ("none", "link", "Fold"):
            ws, replies = initial, []
            audit(ws, reports, xyz, stage, replies)
            audits += 1
            while access and method != "none":
                pair = choose(ws, stage, method)
                if pair is None:
                    break
                # Only this line accesses the hidden origin partition.
                i, j = pair
                b = p[i] == p[j]
                ws = refine(ws, pair, b)
                replies.append((pair, b))
                assert truth in ws
                audit(ws, reports, xyz, stage, replies)
                audits += 1
            result = values(ws, stage, "Fold")
            if access and method != "none":
                assert result == values(full, stage, "Fold")
            traces.append(dict(case=name, method=method, stage=stage, reports=reports, xyz=xyz,
                               replies=replies, Fold=result, link=values(ws, stage, "link"),
                               possible_q=sorted({w[2] for w in ws}),
                               witnesses={str(x): decision(stage, x) for x in sorted({w[2] for w in ws})},
                               truth_status=decision(stage, q)["Fold"]))
    # Remove and restore the affirmative bridge witness, not historical evidence.
    initial = worlds("11111", "000")
    linked = refine(initial, (0, 1), False)
    revision = []
    for stage, replies in (("now", [((0, 1), False)]), ("now", []),
                           ("now", [((0, 1), False)]), ("withdraw_count", []),
                           ("replace_scan", [((0, 1), False)])):
        ws = initial
        for pair, b in replies:
            ws = refine(ws, pair, b)
        audit(ws, "11111", "000", stage, replies)
        audits += 1
        revision.append(dict(stage=stage, replies=replies, Fold=values(ws, stage, "Fold"),
                             Ring=decision(stage, 0)["geometry_only_Ring"]))
    assert values(linked, "now", "Fold") == ("S",)
    assert [x["Fold"] for x in revision] == [("S",), ("G", "S"), ("S",), ("G",), ("S",)]
    assert [x["Ring"] for x in revision] == ["O", "O", "O", "O", "S"]
    return dict(audits=audits, traces=traces, revision=revision,
                query_totals={m: sum(len(t["replies"]) for t in traces if t["method"] == m)
                              for m in ("none", "link", "Fold")})


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
