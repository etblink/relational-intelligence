"""Which row and column matches would make the answer identifiable?"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from construct import PROJECTS, TARGETS
from enumerate_repairs import read, require, write
from images import sources, table


@lru_cache(None)
def choices(parent, project):
    # Every labelled selection, allowing both repeated rows and columns.
    out = []
    for cc in product(range(len(parent[0])), repeat=len(project[0])):
        possible = defaultdict(list)
        for i, s in enumerate(parent):
            possible["".join(s[k] for k in cc)].append(i)
        for rr in product(*(possible[t] for t in project)):
            out.append((rr, cc))
    return out


def match(index, row):
    return str(row.index(index)) if index in row else "-"


def encode(record):
    return " ".join(str(i)+"/"+"".join(map(str, rr))+"/"+"".join(map(str, cc))
                    for i, rr, cc in record)


def assignments(sourceset, y):
    def options(t):
        return [(i, rr, cc) for i, p in enumerate(sourceset) for rr, cc in choices(p, t)]
    projects = [options(p) for p in PROJECTS]
    seen = set()
    for i, rr, cc in options(y):
        key = (i, rr[0], cc[0])
        if key in seen:
            continue
        seen.add(key)
        menus = []
        for possibilities in projects:
            menu = {}
            for j, r, c in possibilities:
                tag = (match(rr[0], r), match(cc[0], c)) if i == j else ("-", "-")
                menu[tag] = (j, r, c)
            menus.append(menu)
        for codes in product(*menus):
            signature = "".join(u for u, v in codes)+"".join(v for u, v in codes)
            yield signature, [m[t] for m, t in zip(menus, codes)]+[(i, rr, cc)]


def check_witness(parents, record, signature, y):
    for (i, rr, cc), target in zip(record, PROJECTS+(y,)):
        actual = tuple("".join(parents[i][a][b] for b in cc) for a in rr)
        require(actual == target, "selection")
    for k in range(2):
        i, rr, cc = record[-1]
        target = i, (rr, cc)[k][0]
        for j, (l, rows, cols) in enumerate(record[:3]):
            hits = [str(u) for u, r in enumerate((rows, cols)[k]) if (l, r) == target]
            require((hits or ["-"]) == [signature[3*k+j]], "match")


def repeated(sig):
    return {t[int(r)][int(c)] for t, r, c in zip(PROJECTS, sig[:3], sig[3:]) if "-" not in (r, c)}


def run():
    single = sorted({r["table"] for r in read("sample.csv") if int(r["choices"])})
    old = [table(x) for x in sources()]
    pools = [(k, (tuple(k.split("/")),)) for k in single]
    for row in read("pairs.csv"):
        i, j = int(row["first"]), int(row["second"])
        pools.append((f"{i}+{j}", (old[i], old[j])))
    answers = defaultdict(set)
    witnesses = {}
    for label, pool in pools:
        for a, y in zip("SA", TARGETS):
            for sig, example in assignments(pool, y):
                answers[sig].add(a)
                if (sig, a) not in witnesses:
                    check_witness(pool, example, sig, y)
                    witnesses[sig, a] = label, encode(example)
    write("matches.csv", "matches answer parent B_C_D_Y",
          ((s, a, *pair) for (s, a), pair in sorted(witnesses.items())))
    reports = []
    def summarize(name, subsets):
        grouped = defaultdict(set)
        for sig in subsets:
            grouped[subsets[sig]].update(answers[sig])
        n = Counter("".join(sorted(v)) for v in grouped.values())
        reports.append((name, n["S"], n["A"], n["AS"]))
        return {k: "".join(sorted(v)) for k, v in grouped.items()}

    questions = []
    for j, p in enumerate("BCD"):
        for k, what in enumerate(("row", "column")):
            for i in "012":
                name = p+"_"+what+i
                q = summarize(name, {sig: sig[j+3*k] == i for sig in answers})
                questions.append((name, q.get(False, "-"), q.get(True, "-")))
    write("questions.csv", "match no yes", questions)
    summarize("rows", {s: s[:3] for s in answers})
    summarize("columns", {s: s[3:] for s in answers})
    summarize("joint", {s: s for s in answers})
    summarize("no_repeat", {s: s for s in answers if not repeated(s)})
    summarize("repeat", {s: s for s in answers if repeated(s)})
    for s in answers:
        require(not repeated(s) or answers[s] == repeated(s), "direct lookup")
    write("relations.csv", "information S_only A_only both", reports)
    print("parents and pairs", len(single), len(pools)-len(single))
    print("one question", Counter((n, y) for k, n, y in questions))
    for r in reports[-5:]:
        print(*r)
    print("unbounded, joint, S-only A-only both inconsistent")
    unbounded = Counter("".join(sorted(repeated("".join(s)))) for s in product("-012", repeat=6))
    print(*(unbounded[k] for k in ("S", "A", "", "AS")))
