"""Can positive evidence distinguish the repairs? Keep the source fixed."""
from itertools import combinations
from construct import location, PROJECTS, TARGETS
from enumerate_repairs import read
from repairs import core, table, write
from images import catalog, images, sources


def shortest(left, right):
    # Find an observation possible on the left with no completion on the right.
    if not left-right:
        return "-", "-", "-"
    for m in sorted(range(512), key=int.bit_count):
        blocked = {x & m for x in right}
        for x in sorted(left-right):
            if x & m not in blocked:
                return m.bit_count(), m, x
    raise ValueError("missing separator")


def run():
    past, _, _ = catalog()
    old = [table(x) for x in sources()]
    families = {k: set() for k in ("pair", "A20", "A", "S", "A20_sample", "A_sample",
                                   "S_sample", "shared7")}
    for r in read("pairs.csv"):
        for i in (int(r["first"]), int(r["second"])):
            families["pair"].add(old[i])
    fits, maps = [], []
    for r in read("minimal.csv"):
        p = tuple(r["table"].split("/"))
        a = r["answer"]
        generated = images(p)
        hits = [i for i, v in enumerate(old) if core(v) in generated]
        best = (hits[0], *location(p, old[hits[0]])) if hits else ("-", "-", "-")
        fits.append((a, r["table"], len(hits), *best))
        for k, t in zip("BCDY", PROJECTS+(TARGETS["SA".index(a)],)):
            maps.append((a, r["table"], k, *location(p, t)))
        families[a].add(p)
        if len(p)*len(p[0]) == 20:
            families["A20"].add(p)
            if hits:
                families["A20_sample"].add(p)
        if hits:
            families[a+"_sample"].add(p)
    families["shared7"] = families["A"] & families["S"]
    write("sample.csv", "answer table choices source rows columns", fits)
    write("all_maps.csv", "answer table project rows columns", maps)
    profiles = {key: past.union(*(images(v) for v in parents)) if parents else set()
                for key, parents in families.items()}
    small, large = {}, {}
    for n, counts in [(3, small), (4, large)]:
        for x in range(1 << (n*n)):
            k = core(table(x, n, n))
            counts.setdefault(k, []).append(x)
    outcomes = {}
    for name, patterns in profiles.items():
        outcomes[name] = [{x for k, labels in counts.items() if k in patterns for x in labels}
                          for counts in (small, large)]
        print(name, "parents", len(families[name]), "projects", *map(len, outcomes[name]))
    write("patterns.csv", "form min3 n3 min4 n4 "+" ".join(profiles),
          (("/".join(k), min(small.get(k, ["-"])), len(small.get(k, [])), min(large[k]),
            len(large[k]), *(int(k in patterns) for patterns in profiles.values())) for k in sorted(large)))
    contrasts = []
    for a, b in combinations(outcomes, 2):
        for u, v in ((a, b), (b, a)):
            l3, l4 = outcomes[u]
            r3, r4 = outcomes[v]
            n, m, x = shortest(l3, r3)
            w = min(l4-r4, default="-")
            contrasts.append((u, v, len(l3-r3), n, m, x, len(l4-r4), w))
            if u == "pair" or v == "pair" or (u, v) in (("A", "S"), ("S", "A")):
                print(*contrasts[-1])
    write("contrasts.csv", "possible excluded n3 checks mask example3 n4 example4", contrasts)
