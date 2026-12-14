"""Read the stored messages back against literal identities and outcomes."""

import csv
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product

IDS = tuple(range(5))
PAIRS = tuple(combinations(IDS, 2))
AXES = "AS"
STORES = ("list_first", "table_first", "table_second", "list_both", "table_both",
          "archived", "withdrawal")


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def read(name):
    with open(name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def normalize(values):
    names = {}
    return "".join(str(names.setdefault(item, len(names))) for item in values)


def old_review(a, b, kept, reviewer):
    a_count = len({a[i] for i in kept})
    b_count = len({b[i] for i in kept})
    if reviewer == 0:
        return a_count >= 3
    if reviewer == 1:
        return b_count >= 3
    return any(len({a[i] for i in triple}) == len({b[i] for i in triple}) == 3
               for triple in combinations(kept, 3))


def new_queries():
    questions = []
    for kept in PAIRS:
        for axis in range(2):
            questions.append(("fresh", axis, kept, None))
            questions.extend(("linked", axis, kept, i) for i in IDS if i not in kept)
    return tuple(questions)


def new_review(panel, query):
    family, axis, keep, link = query
    active = [[column[i] for i in keep] for column in panel]
    active[0].append("new-author")
    active[1].append("new-source")
    if family == "fresh":
        return len(set(active[axis])) == 3
    active[axis][-1] = panel[axis][link]
    return len(set(active[0])) == len(set(active[1])) == 3


def old_checks(panel):
    return tuple(panel[axis][a] == panel[axis][b] for axis in range(2) for a, b in PAIRS)


def archive(keep, mode):
    return tuple(i + 10*axis for axis in range(2) for i, pair in enumerate(PAIRS)
                 if mode == "all" or not set(keep).intersection(pair))


def cells(records, name):
    result = defaultdict(list)
    for index, record in enumerate(records):
        result[record[name]].append(index)
    return result


def verify_alignments(records, partitions):
    for row in read("alignment.csv"):
        def smoothing(name):
            return {(a, b): Fraction(1, len(cell))
                    for cell in partitions[name].values() for a in cell for b in cell}
        left = smoothing(row["left"])
        right = smoothing(row["right"])
        inner = sum(left[p] * right[p] for p in left.keys() & right.keys())
        self_inner = sum(value**2 for value in left.values())
        require((inner-1)/(self_inner-1) == Fraction(row["cka"]), row)
        shared = sum(i < j for i,j in left.keys() & right.keys())
        require(shared == int(row["shared_pairs"]), row)
        require((self_inner-1)/(len(records)-1) == Fraction(row["shuffle_mean"]), row)


def verify_recall(records, partitions, questions, replies, checks, index):
    saved = read("scores.csv")
    totals = defaultdict(Counter)
    for name in sorted({r["memory"] for r in saved}):
        for q, query in enumerate(questions):
            family, axis, keep, link = query
            for mode in ("all", "retired"):
                row = totals[name, family, AXES[axis], mode]
                permitted = archive(keep, mode)
                row["cases"] += len(records)
                for members in partitions[name].values():
                    answers = {replies[i][q] for i in members}
                    if len(answers) == 1:
                        row["definite_before"] += len(members)
                        continue
                    found = False
                    for comparison in permitted:
                        # An exact answer function must factor through the reply.
                        allowed = defaultdict(set)
                        for i in members:
                            allowed[checks[i][comparison]].add(replies[i][q])
                        if all(len(values) == 1 for values in allowed.values()):
                            found = True
                            break
                    if found:
                        row["repaired"] += len(members)
                    else:
                        row["open_after"] += len(members)
                        transcript = defaultdict(list)
                        for i in members:
                            transcript[tuple(checks[i][j] for j in permitted)].append(replies[i][q])
                        row["open_after_all"] += sum(len(group) for group in transcript.values()
                                                    if len(set(group)) == 2)
    require(len(totals) == len(saved) and len(saved) == 40, "score rows")
    for row in saved:
        values = list(row)
        expected = totals[tuple(row[k] for k in values[:4])]
        require(all(expected[key] == int(row[key]) for key in values[4:]), row)
    for witness in read("witnesses.csv"):
        a, b = (index[witness[f"author{i}"], witness[f"source{i}"]] for i in range(2))
        query = from_row(witness)
        q = questions.index(query)
        require(records[a][witness["memory"]] == records[b][witness["memory"]], witness)
        require(replies[a][q] == int(witness["answer0"]) != int(witness["answer1"]) == replies[b][q], witness)
        permitted = archive(query[2], witness["archive"])
        if witness["check"]:
            literal = witness["check"]
            i,j = int(literal[1])-1, int(literal[2])-1
            fact = 10*AXES.index(literal[0]) + PAIRS.index((i,j))
            require(fact in permitted and checks[a][fact] != checks[b][fact], witness)
        else:
            require(all(checks[a][j] == checks[b][j] for j in permitted), witness)
    print("literal arrival counts and every saved recheck witness agree")


def from_row(row):
    return (row["family"], AXES.index(row["axis"]), tuple(int(c)-1 for c in row["kept"]),
            None if not row["anchor"] else int(row["anchor"])-1)


def verify_transfer(records, partitions, questions, replies, index, world):
    for row in read("transfer.csv"):
        receiver, decoder = row["receiving"], row["decoder"]
        local = receiver.split("_")[0] + "_vertex"
        queries = [q for q, t in enumerate(questions) if t[0] == row["family"]]
        stats = Counter()
        predictions = {code: [set(replies[i][q] for i in members) for q in queries]
                       for code, members in partitions[decoder].items()}
        for members in partitions[receiver].values():
            stats["anchor_count"] += 1
            *test, anchor = sorted(members, key=lambda i: -int(records[i][local]))
            observed_code = records[anchor][decoder]
            for i in test:
                stats["heldout"] += 1
                stats["wrong_code"] += records[i][decoder] != observed_code
                for q, predicted in zip(queries, predictions[observed_code], strict=True):
                    stats["cases"] += 1
                    if len(predicted) == 2:
                        stats["open"] += 1
                    elif replies[i][q] in predicted:
                        stats["correct"] += 1
                    else:
                        stats["wrong"] += 1
        require(all(int(row[name]) == stats[name] for name in stats)
                and all(stats[name] == int(row[name]) for name in list(row)[2:] if name != "family"), row)
    for r in read("transfer_examples.csv"):
        a = index[r["author_anchor"], r["source_anchor"]]
        b = index[r["author_heldout"], r["source_heldout"]]
        q = from_row(r)
        obs = partitions[r["decoder"]][records[a][r["decoder"]]]
        require(records[a][r["receiving"]] == records[b][r["receiving"]]
                and {new_review(world[i], q) for i in obs} == {bool(int(r["answer"]))}
                and new_review(world[b], q) == int(r["truth"]) != int(r["answer"]), r)
    print("held-out bridge counts and every saved false certainty agree")


def run():
    records = read("encodings.csv")
    world = [(r["author"],r["source"]) for r in records]
    index = {panel: i for i, panel in enumerate(world)}
    named = {normalize(s) for s in product(range(5), repeat=5)}
    require(len(world) == len(index) == 2704 and set(world) == set(product(named, repeat=2)), "population")
    partitions = {name: cells(records, name) for name in STORES}
    old = [tuple(old_review(a,b,t,j) for k in (4,3) for t in combinations(IDS,k) for j in range(3))
           for a,b in world]
    for name, buckets in partitions.items():
        require(len(buckets) <= 2048 and set(buckets) == set(map(str, range(len(buckets)))), name)
        if name != "withdrawal":
            require(Counter(map(len, buckets.values())) == {1:1392,2:656}, name)
        require(all(len({old[i] for i in cell}) == 1 for cell in buckets.values()), name)
    print("seven memories preserve the literal answers to", len(world)*45, "withdrawal decisions each")
    verify_alignments(records, partitions)
    questions = new_queries()
    replies = [tuple(new_review(panel,q) for q in questions) for panel in world]
    checks = [old_checks(panel) for panel in world]
    require(len(questions) == len(set(questions)) == 80, "query population")
    verify_recall(records, partitions, questions, replies, checks, index)
    verify_transfer(records, partitions, questions, replies, index, world)
