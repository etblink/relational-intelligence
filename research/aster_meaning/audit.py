"""Separate literal reconstruction. Only the historical check imports prior code."""
from collections import Counter, defaultdict
import csv
import json
from itertools import combinations, product
from pathlib import Path
import sys

DATA = Path(__file__).with_name("results")
PACKETS = list(map("".join, product(".+-", repeat=4)))
WORLDS = [f"{i:09b}" for i in range(512)]
STAGES = ("withdraw_scan", "replace_scan", "withdraw_count")
PAIRS = dict(Ring="RE", Lake="RM", Fold="EM")
NAMES = ("M1.10 M1.01 M2.10 M2.01 W1.10 W1.01 W2.10 W2.01 "
         "Mdiff.10 Mdiff.01 Wdiff.10 Wdiff.01 origin").split()
INDIV = {*range(8), 12}
ATOMS = [i for i, w in enumerate(WORLDS) if all(w[j] != w[j+1] for j in range(0, 8, 2))]


def read(name):
    with (DATA / (name + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))


def labels(tree):
    return " ".join(NAMES[i] for i in tree) or "none"


def answers(w):
    xor = [w[j] != w[j+2] for j in (0, 1, 4, 5)]
    return (*map(int, w[:8]), *map(int, xor), int(w[8]))


def literal(packet, w):
    reports = []
    for slot, sign in enumerate(packet):
        if sign == ".":
            continue
        scope = "RE" if slot < 2 else "EM"
        lookup = {"00": scope if sign == "+" else "", "11": scope if sign == "-" else "",
                  "10": scope[0], "01": scope[1]}
        meaning = lookup[w[2*slot:2*slot+2]]
        source = "m" if slot < 2 or w[-1] == "1" else "w"
        reports.append((source, meaning, sign))
    out = []
    for added in ([("g", "E", "+")], [("g", "E", "+"), ("s", "R", "+")],
                  [("s", "R", "-")]):
        positive = [(s, t) for s, roles, sign in reports + added if sign == "+" for t in roles]
        negative = {t for _, roles, sign in reports + added if sign == "-" for t in roles}
        pairs = {frozenset((a, b)) for (x, a), (y, b) in combinations(positive, 2) if x != y}
        for pair in PAIRS.values():
            support = frozenset(pair) in pairs
            adverse = bool(negative.intersection(pair))
            out.append("GSOC"[support + 2 * adverse])
    return out


def historical(cases):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "archive_revision"))
    import prototype as old
    archive = old.load()
    original = {x.code(): x for x in old.readings(archive, True)}
    assert len(ATOMS) == len(original) == 32
    for p, cols in cases.items():
        table = old.investigate(archive, p, list(original.values()))
        for j in ATOMS:
            w = WORLDS[j]
            code = "".join(s[0 if w[k] == "1" else 1] for k, s in
                           zip((0, 2, 4, 6), ("RE", "RE", "EM", "EM"))) + w[8]
            assert [table[key][original[code]].status for key in product(STAGES, PAIRS)] == [
                col[j] for col in cols]


REPLIES = list(map(answers, WORLDS))
MATCH = [[w[k:k+2] == w[k+2:k+4] for w in WORLDS] for k in (0, 4)]
Q = range(13)
GROUPS = {}
for i in Q:
    for j in [-1, *Q]:
        if i == j:
            continue
        parts = defaultdict(list)
        for n, replies in enumerate(REPLIES):
            parts[replies[i], replies[j] if j != -1 else -1].append(n)
        GROUPS[i, j] = parts
        assert all(len(g) == (256 if j == -1 else 128) for g in parts.values())


def groups(tree):
    if not tree:
        return {"": list(range(512))}
    if len(tree) == 1:
        return {str(a): v for (a, _), v in GROUPS[tree[0], -1].items()}
    return {str(a)+str(b): GROUPS[tree[0], tree[1+a]][a, b]
            for a, b in product(range(2), repeat=2)}


def count(cols, pool):
    return sum(len(set(map(column.__getitem__, pool))) == 1 for column in cols) * len(pool)


def scores(cols):
    total = {(): (count(cols, range(512)), 0)}
    for i in Q:
        total[i,] = (sum(count(cols, v) for v in GROUPS[i, -1].values()),
                     sum(count(MATCH, v) for v in GROUPS[i, -1].values()))
    halves = {}
    for i, j in combinations(Q, 2):
        for (a, b), v in GROUPS[i, j].items():
            d, r = count(cols, v), count(MATCH, v)
            for key in ((i, j, a), (j, i, b)):
                x, y = halves.get(key, (0, 0))
                halves[key] = x+d, y+r
    for i, j, k in product(Q, repeat=3):
        if i != j and i != k:
            u, v = halves[i, j, 0]
            a, b = halves[i, k, 1]
            total[i, j, k] = u+a, v+b
    assert len(total) == 1886
    return total


def pick(totals):
    trees = [t for t in totals if len(t) == 3]
    eligible = dict(none=[()], one=[(i,) for i in Q],
                    fixed=[t for t in trees if t[1] == t[2]],
                    individual=[t for t in trees if set(t) <= INDIV], decision=trees, relation=trees)
    def rank(t, method):
        d, r = totals[t]
        return (-r, -d, t) if method == "relation" else (-d, -r, t)
    return {m: min(opts, key=lambda t: rank(t, m)) for m, opts in eligible.items()}


def verify_transcript(cols, pool, row):
    assert int(row["remaining"]) == len(pool)
    relation = "".join("?" if len({r[i] for i in pool}) > 1 else "S" if r[pool[0]] else "D"
                       for r in MATCH)
    assert relation == row["fields"]
    reported = row["outcomes"].split()
    assert len(reported) == 9
    total = Counter()
    for column, text in zip(cols, reported):
        values = [column[i] for i in pool]
        assert set(values) == set(text) and len(text) == len(set(values))
        prediction = {column[i] for i in pool if i in ATOMS}
        if len(prediction) == 1:
            right = values.count(prediction.pop())
            total["correct"] += right
            total["wrong"] += len(pool)-right
        else:
            total["open" if prediction else "inconsistent"] += len(pool)
    for k in ("correct", "wrong", "open", "inconsistent"):
        assert total[k] == int(row[k])
    return total


def verify_main():
    truth = {(x["packet"], x["stage"], x["proposal"]): x for x in read("truth")}
    selected = {(x["packet"], x["policy"]): x for x in read("policies")}
    records = {(x["packet"], x["policy"], x["reply"]): x for x in read("transcripts")}
    front = defaultdict(dict)
    for x in read("frontier"):
        front[x["packet"]][int(x["decisions"]), int(x["relations"])] = x["questions"]
    projected = Counter()
    cases, totals, plans = {}, {}, {}
    summary = defaultdict(Counter)
    for p in PACKETS:
        cols = cases[p] = list(zip(*(literal(p, w) for w in WORLDS)))
        for key, col in zip(product(STAGES, PAIRS), cols):
            r = truth.pop((p, *key))
            for k, codes in (("support", "SC"), ("opposition", "OC")):
                assert int(r[k], 16) == sum(1 << j for j, c in enumerate(col) if c in codes)
        s = totals[p] = scores(cols)
        plans[p] = pick(s)
        first = {}
        for t in s:
            if len(t) == 3:
                first.setdefault(s[t], labels(t))
        assert {k: v for k, v in first.items() if not any(
            a >= k[0] and b >= k[1] and (a, b) != k for a, b in first)} == front[p]
        for tag, t in plans[p].items():
            r = selected.pop((p, tag))
            assert r["questions"] == labels(t)
            groups_t = groups(t)
            same = sum(len(g) for g in groups_t.values() for a in MATCH if all(a[i] for i in g))
            d, k = s[t]
            counts = dict(packets=1, decisions=d, distinct=k-same, same=same, unknown=1024-k)
            assert all(int(r[key]) == v for key, v in counts.items() if key != "packets")
            for kind in ("all", "incomplete" if "." in p else "complete"):
                summary[kind, tag].update(counts, relations=k)
            if tag in ("decision", "relation"):
                for reply, g in groups_t.items():
                    cnt = verify_transcript(cols, g, records.pop((p, tag, reply)))
                    if tag == "decision":
                        projected.update(cnt)
    assert not records and not truth and not selected
    for r in read("totals"):
        for k, v in summary.pop((r["scope"], r["policy"])).items():
            assert v == int(r[k])
    assert not summary
    for p in PACKETS:
        for swapped in (p[1::-1] + p[2:], p[:2] + p[3:1:-1]):
            assert set(front[p]) == set(front[swapped])
            for method, t in plans[p].items():
                assert totals[p][t] == totals[swapped][plans[swapped][method]]
    print("Narrow replay", dict(projected))
    return cases, totals, plans


def resolved(cols, plan):
    return {(i, j) for pool in groups(plan).values() for j, col in enumerate(cols)
            if len({col[i] for i in pool}) == 1 for i in pool}


def verify_transfer(cases, totals, plans):
    overlaps = {(x["before"], x["after"]): x for x in read("overlap")}
    reuse = {r["packet"]: r for r in read("reuse")}
    for p in PACKETS:
        incoming = [q for q in PACKETS if q.count(".") == p.count(".") - 1
                    and all(a == "." or a == b for a, b in zip(p, q))]
        for target in [p, *incoming]:
            r = overlaps.pop((p, target))
            a, b = [resolved(cases[target], plans[p][tag]) for tag in ("decision", "individual")]
            measured = len(a & b), len(a-b), len(b-a), 4608-len(a | b)
            assert measured == tuple(int(r[k]) for k in ("both", "gain", "loss", "neither"))
        if not incoming:
            continue
        row = reuse.pop(p)
        assert int(row["arrivals"]) == len(incoming)
        for tag in ("decision", "individual"):
            selected = plans[p][tag]
            def future(t):
                return sum(totals[new][t][0] for new in incoming)
            options = [t for t in totals[p] if len(t) == 3 and
                       (tag != "individual" or set(t) <= INDIV)]
            best = min(options, key=lambda t: (-totals[p][t][0], -future(t), -totals[p][t][1], t))
            assert int(row[tag]) == future(selected) and int(row[tag+"_best"]) == future(best)
            assert row[tag+"_tree"] == labels(best)
    assert not overlaps and not reuse
    for r in read("witnesses"):
        n = int(r["world"], 2)
        col = cases[r["after"]][list(product(STAGES, PAIRS)).index((r["stage"], r["proposal"]))]
        for tag in ("individual", "decision"):
            t = plans[r["before"]][tag]
            pool = groups(t)[r[tag+"_reply"]]
            assert n in pool and labels(t) == r[tag]
            assert {col[j] for j in pool} == set(r[tag+"_set"])
            assert (len(r[tag+"_set"]) == 1) == ((tag == "decision") == (r["direction"] == "gain"))



def verify_export(cases, plans):
    text = (DATA / "Aster-questions.html").read_text(encoding="utf8")
    obj, _ = json.JSONDecoder().raw_decode(text.split("const data=")[1])
    assert obj["labels"] == NAMES
    count_checked = 0
    for p in PACKETS:
        for method in ("decision", "individual", "relation", "fixed"):
            tree = plans[p][method]
            for reply, (q, fields, tests, statuses) in obj["records"][p][method].items():
                group = groups(tree if len(reply) == 2 else tree[:len(reply)])[reply]
                expected = tree[0] if not reply else tree[1+int(reply)] if len(reply) == 1 else None
                assert q == expected
                for j in range(2):
                    same = {MATCH[j][w] for w in group}
                    assert fields[j] == ("?" if len(same) == 2 else "S" if True in same else "D")
                for slot in range(4):
                    meanings = {int(WORLDS[w][2*slot:2*slot+2], 2) for w in group}
                    assert meanings == set(map(int, tests[slot]))
                assert len(statuses) == 9
                for idx, col in enumerate(cases[p]):
                    assert set(statuses[idx]) == {col[w] for w in group}
                count_checked += 1
    assert count_checked == 2268
    print("Checked 2268 states in the interactive export.")


if __name__ == "__main__":
    cases, totals, plans = verify_main()
    historical(cases)
    verify_transfer(cases, totals, plans)
    verify_export(cases, plans)
    print("Checked 373248 decision labels, 23328 old cases, 151632 plans, all frontiers,")
    print("648 transcripts, label swaps, 216 arrivals, arrival optima and four witnesses.")
