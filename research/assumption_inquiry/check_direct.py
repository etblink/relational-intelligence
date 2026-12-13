"""Check each possible answer to up to two questions after the direct choice."""
from collections import Counter
from itertools import combinations, permutations, product
from direct import after, choose
from reference import direct, labelings, require, rows
from audit import write


def evidence(name, bits):
    a, b, c, d, e = name
    known = (a+b, a+c, b+c, c+d, d+e)
    return tuple((x, y, int(v)) for (x, y), v in zip(known, bits))


def menu_for(prefix, order):
    a, b, c, d, e = order
    return tuple(prefix+"".join(sorted(edge)) for edge in (a+e, b+d, b+e, c+e))


def triples(a, s):
    return sum(1 << j for j, t in enumerate(combinations(range(4), 3))
               if len(set(a[i] for i in t)) == len(set(s[i] for i in t)) == 3)


def run():
    summary, tests, witness = Counter(), Counter(), {}
    labels = labelings()

    def examine(kind, key, facts, menu, group):
        # The chooser gets comparisons and the legal menu only.
        pick = choose(facts, menu)
        records = [(bits, truth, triples(a, s)) for (a, s), (truth, bits) in group.items()]
        best = None
        for k in range(3):
            for indices in combinations(range(len(menu)), k):
                questions = tuple(menu[i] for i in indices)
                buckets = {}
                for bits, truth, t in records:
                    code = tuple(int(bits[i]) for i in indices)
                    yes, common = buckets.get(code, (0, 15))
                    buckets[code] = yes | (1 << truth), common & t
                guaranteed = True
                for reply in product(range(2), repeat=k):
                    verdict = after(facts, questions, reply)
                    if reply not in buckets:
                        require(verdict is None, "infeasible branch")
                        continue
                    mask, common = buckets[reply]
                    y = (None, 0, 1, "?")[mask]
                    require(verdict == (y, common), (key, questions, reply, verdict))
                    tests[kind, k, "branches"] += 1
                    if y == "?":
                        guaranteed = False
                    if y == 1:
                        tests[kind, k, "forced_yes"] += 1
                        if not common:
                            tests[kind, k, "unnamed"] += 1
                            witness.setdefault((kind, k), (*key, " ".join(questions) or "-",
                                                           "".join(map(str, reply)) or "-", len(records)))
                if guaranteed and best is None:
                    best = questions
        require(pick == best, (key, pick, best))
        summary[kind, -1 if pick is None else len(pick)] += 1
        return pick

    for perm in permutations("1234"):
        name = "".join(perm)+"5"
        menus = menu_for("A", "12345")+menu_for("S", name)
        for (a, s), group in direct(labels, name).items():
            facts = (evidence("12345", a), evidence(name, s))
            examine("initial", (name, a, s), facts, menus, group)
    first = []
    for i, r in enumerate(rows("minimum.csv")):
        diffs = [r[k].split() for k in ("a_diff", "s_diff")]
        facts = tuple(tuple((x, y, 0) for x, y in group) for group in diffs)
        pools = [[p for p in labels if all(p[int(x)-1] != p[int(y)-1] for x, y in group)]
                 for group in diffs]
        a, s = [tuple(k+x+y for x, y in combinations("12345", 2) if x+y not in diff)
                for k, diff in zip("AS", diffs)]
        for blocked in [(), *product(a, s)]:
            menu = tuple(t for t in a+s if t not in blocked)
            group = {}
            for p, q in product(*pools):
                b = tuple((p if k == "A" else q)[int(x)-1] == (p if k == "A" else q)[int(y)-1]
                          for k, x, y in menu)
                group[p, q] = int(bool(triples(p, q))), b
            pick = examine("limited" if blocked else "reverse", (i, "-", "-"), facts, menu, group)
            if i == 0:
                first.append((" ".join(blocked) or "-", " ".join(pick) if pick is not None else "-"))
    write("chosen.csv", "unavailable guaranteed_questions", first)
    write("direct.csv", "group questions branches forced_yes unnamed",
          ((g, k, *(tests[g, k, key] for key in ("branches", "forced_yes", "unnamed")))
           for g, k in sorted({v[:2] for v in tests})))
    write("unnamed.csv", "group length layout author_bits source_bits checks replies initial_worlds",
          ((*k, *v) for k, v in sorted(witness.items())))
    write("guarantee.csv", "group questions histories", ((*k, v) for k, v in sorted(summary.items())))
    print("guaranteed decision budgets (-1 if above two or unavailable)", sorted(summary.items()))
    print("all projected answer sets and common triples agree, branches",
          sum(tests[k] for k in tests if k[2] == "branches"))
