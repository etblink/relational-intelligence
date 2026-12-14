"""Rebuild answers directly from literal slots, independently of the prototype."""
from collections import Counter, defaultdict
from copy import deepcopy
import csv
from itertools import combinations, product
from pathlib import Path

OUT = Path(__file__).with_name("results")
ASK = ("music", "weaving", "origin")
RULES = {"Ring": "RE", "Lake": "RM", "Fold": "EM"}
EVENTS = ("now", "withdraw_scan", "replace_scan", "withdraw_count")
ORDINARY = [m + w + d for m, w, d in product(("RE", "ER"), ("EM", "ME"), "01")]
BROAD = ["".join(x) for x in product("RE", "RE", "EM", "EM", "01")]
EXTRA = [x for x in BROAD if x not in ORDINARY]
SLOTS = ("M1", "M2", "W1", "W2")


def rows(name):
    with (OUT / name).open(newline="") as f:
        return list(csv.DictReader(f))


def cards(packet, event):
    findings = {slot: sign for slot, sign in zip(SLOTS, packet) if sign != "."}
    if event in ("now", "withdraw_count"):
        findings["G1"] = "-"
    if event != "withdraw_count":
        findings["G2"] = "+"
    if event == "replace_scan":
        findings["G3"] = "+"
    return findings


def literal(records, w, pair):
    roles = dict(G1="R", G2="E", G3="R", **dict(zip(SLOTS, w)))
    sources = dict(G1="scan", G2="count", G3="scan", M1="a", M2="a",
                   W1=w[-1], W2=w[-1])
    if w[-1] == "1":
        sources["M1"] = sources["M2"] = "1"
    pos, neg = set(), set()
    for x, y in combinations(sorted(records), 2):
        if (records[x] == records[y] == "+" and sources[x] != sources[y]
                and roles[x] + roles[y] in (pair, pair[::-1])):
            pos.add((x, y))
    for x in records:
        if records[x] == "-" and roles[x] in pair:
            neg.add((x,))
    code = ("C" if neg else "S") if pos else ("O" if neg else "G")
    return code, (pos, neg)


def result(groups, status):
    return ["".join(sorted(set(status[w] for w in group))) for group in groups]


def partitions(pool, i):
    return [[w for w in pool if branch(w, i) == b] for b in (0, 1)]


def branch(w, i):
    return int(w[i] != "RREE0"[i])


def fixed(groups, status, proofs):
    out = []
    for group in groups:
        known = all(not set.union(*(proofs[w][bit] for w in group))
                    or set.intersection(*(proofs[w][bit] for w in group))
                    for bit in range(2))
        out.append(status[group[0]] if known else "?")
    return "|".join(out)


def choices(records, pair, bit, proofs, groups):
    # All texts have the same length. Motif and filler words cannot
    # distinguish documents. Score the remaining query words directly.
    from math import log
    n = len(records)
    terms = {r: {records[r]} for r in records}
    for rid in records:
        if rid.startswith("G"):
            terms[rid].add("E" if rid == "G2" else "R")
    ranks = Counter()
    for token in [*pair, "+-"[bit]]:
        matches = [rid for rid, tokens in terms.items() if token in tokens]
        for rid in matches:
            ranks[rid] += log((n + 1) / (len(matches) + 0.5))
    ordered = tuple(sorted(records, key=lambda r: (-ranks[r], r))[:2])
    k = len(ordered)
    candidates = sorted(combinations(sorted(records), k))
    ties = [ids for ids in candidates
            if sorted(ranks[i] for i in ids) == sorted(ranks[i] for i in ordered)]

    def hit(w, ids):
        return any(set(p) <= set(ids) for p in proofs[w][bit])

    def opt(ws):
        scores = [sum(hit(w, ids) for w in ws) for ids in candidates]
        return candidates[scores.index(max(scores))]

    blind, informed = opt(ORDINARY), [opt(g) for g in groups]
    per = {w: ids for g, ids in zip(groups, informed) for w in g}
    hits = lambda func: "".join(str(int(func(w))) for w in ORDINARY)
    saved = dict(text=" ".join(ordered), blind=" ".join(blind),
                 informed="|".join(" ".join(ids) for ids in informed),
                 exists=hits(lambda w: bool(proofs[w][bit])),
                 bm25=hits(lambda w: hit(w, ordered)), no_reply=hits(lambda w: hit(w, blind)),
                 reply=hits(lambda w: hit(w, per[w])))
    bounds = "".join("1" if all(hit(w, ids) for ids in ties) else
                     "?" if any(hit(w, ids) for ids in ties) else "0" for w in ORDINARY)
    return saved, bounds


def index(name, *keys):
    data = rows(name)
    indexed = {tuple(r[k] for k in keys): r for r in data}
    assert len(data) == len(indexed)
    return indexed


def outcome(prediction, truth):
    if prediction in ("G", "O", "S", "C"):
        return "right" if prediction == truth else "wrong"
    return "open"


def reference():
    assert [r["code"] for r in rows("readings.csv")] == ORDINARY + EXTRA
    qs = index("questions.csv", "packet")
    main = index("decisions.csv", "packet", "stage", "proposal")
    alt = index("direct.csv", "packet", "stage", "proposal")
    docs = index("retrieval.csv", "packet", "stage", "proposal", "sign")
    totals = defaultdict(Counter)
    reopen = Counter()
    direct_counts, errors = defaultdict(Counter), Counter()
    for packet in map("".join, product(".+-", repeat=4)):
        policy = qs.pop((packet,))
        score = {q: [0, 0] for q in ASK}
        for event, name in product(EVENTS, RULES):
            key = packet, event, name
            row = main.pop(key)
            records = cards(packet, event)
            cases = {w: literal(records, w, RULES[name]) for w in BROAD}
            status = {w: cases[w][0] for w in cases}
            proofs = {w: cases[w][1] for w in cases}
            assert row["truth"] == "".join(map(status.get, ORDINARY))
            assert row["extra_truth"] == "".join(map(status.get, EXTRA))
            assert row["none"] == result([ORDINARY], status)[0]
            for q, i in zip(ASK, (0, 2, 4)):
                groups = partitions(ORDINARY, i)
                predictions = result(groups, status)
                assert row[q] == "|".join(predictions)
                score[q][event != "now"] += sum(len(g) for g, p in zip(groups, predictions)
                                                 if len(p) == 1)
            q = policy["future"]
            i = {"music": 0, "weaving": 2, "origin": 4}[q]
            groups = partitions(ORDINARY, i)
            assert row["fixed"] == fixed(groups, status, proofs)
            assert row["expanded"] == "|".join(result(partitions(BROAD, i), status))
            prior = {w: literal(cards(packet, "now"), w, RULES[name])[0] for w in ORDINARY}
            assert row["retained"] == "|".join(result(groups, prior))
            for w in ORDINARY:
                b = branch(w, i)
                pred = {a: row[a].split("|")[branch(w, j)] for a, j in zip(ASK, (0, 2, 4))}
                pred.update(none=row["none"], present=pred[policy["present"]], future=pred[q],
                            all_checks=status[w])
                for method in ("fixed", "retained", "expanded"):
                    pred[method] = row[method].split("|")[b]
                for method, value in pred.items():
                    verdict = outcome(value, status[w])
                    if event != "now" and name in ("Ring", "Lake") and status[w] == "S":
                        reopen[method] += int(value == "S")
                    totals[event, method][verdict] += 1
                    if event != "now":
                        totals["revised", method][verdict] += 1
                        if prior[w] != status[w] and method in ("retained", "future"):
                            totals["changed", method][verdict] += 1
            if event == "now":
                continue
            repair = alt.pop(key)
            j = i + int(i < 4 and packet[i] == "." and packet[i+1] != ".")
            assert repair["direct"] == q + ("2" if j != i else "")
            for tag, pool in (("restricted", ORDINARY), ("expanded", BROAD)):
                expected = result(partitions(pool, j), status)
                assert repair[tag] == "|".join(expected), (key, tag, repair, expected, j)
                for w in ORDINARY + EXTRA:
                    old = row[q if tag == "restricted" else tag].split("|")[branch(w, i)]
                    new = expected[branch(w, j)]
                    if w in ORDINARY and tag == "restricted":
                        assert old == new
                    before, after = outcome(old, status[w]), outcome(new, status[w])
                    if w in EXTRA:
                        totals["extra", tag][before] += 1
                        direct_counts[tag][after] += 1
                        if tag == "restricted":
                            errors[before, after] += 1
            for bit, field in enumerate(("support", "opposition")):
                search = docs.pop((*key, "+-"[bit]))
                expected, bounds = choices(records, RULES[name], bit, proofs, groups)
                assert search["question"] == q and bounds == repair[field]
                assert all(search[k] == v for k, v in expected.items()), (key, expected, search)
        for q, (n, f) in score.items():
            assert policy[q] == f"{n}/{f}"
        # Explicit two-step tie breaks. Never use an individual realized reply.
        for key, axis in (("present", 0), ("future", 1)):
            best = max(x[axis] for x in score.values())
            tied = [q for q in ASK if score[q][axis] == best]
            assert policy[key] == max(tied, key=lambda q: score[q][1-axis])
        n1, f1 = score[policy["present"]]
        n2, f2 = score[policy["future"]]
        assert (n1 - n2, f2 - f1) == (int(policy["cost"]), int(policy["gain"]))
    assert not (main or alt or docs or qs)
    for row in rows("totals.csv"):
        c = totals.pop((row["stage"], row["method"]))
        assert c == Counter({k: int(row[k]) for k in ("right", "open", "wrong")})
    assert not totals
    print("Checked 81 choices, 972 judgment rows, 729 repair rows and 1458 retrieval rows.")
    print("Recovered support for an originally opposed proposal", dict(reopen))
    print("Direct checks on extra readings", dict(direct_counts))
    print("Restricted model transitions on extra readings", errors)


def invariance():
    # Separate from the preceding oracle. Exercise the actual reader on edited inputs.
    import prototype as p
    data = p.load()
    alt = deepcopy(data)
    alt["old"].reverse()
    alt["imports"].reverse()
    alt["extras"].append(dict(id="D3", kind="copy", of="M1"))
    alt["old"].append(dict(id="X", kind="finding", object="Other", sign="+"))
    for card in alt["cards"].values():
        card["local"] = {"alias_" + k: v for k, v in card["local"].items()}
    for r in alt["imports"]:
        r["term"] = "alias_" + r["term"]
    for packet in map("".join, product(".+-", repeat=4)):
        for fixture in (data, alt):
            before = deepcopy(fixture)
            worlds = p.readings(fixture, True)
            assert set(w.code() for w in worlds) == set(BROAD)
            table = p.investigate(fixture, packet, worlds)
            assert fixture == before
            for w in worlds:
                for name, pair in RULES.items():
                    assert table["old", name][w].status == ("G" if name == "Fold" else "O")
                    for event in EVENTS:
                        expected = literal(cards(packet, event), w.code(), pair)
                        actual = table[event, name][w]
                        assert (actual.status, tuple(actual)) == expected
    print("Rechecked all named witnesses under renaming, reordering, duplicate and scope controls.")


if __name__ == "__main__":
    reference()
    invariance()
