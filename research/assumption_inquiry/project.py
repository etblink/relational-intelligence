"""Check the information bounds directly by grouping projected replies."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from reference import direct, labelings, require, rows
from audit import write


def solve(group):
    raw = defaultdict(set)
    for answer, bits in group.values():
        raw[bits].add(answer)

    # Each full response pattern is classified yes, no or unresolved.
    data = [(b, tuple(sorted(targets))) for b, targets in raw.items()]
    points = tuple(range(len(data)))

    @lru_cache(None)
    def can(ids, steps):
        if len({data[i][1] for i in ids}) == 1:
            return True
        if not steps or len({data[i][1] for i in ids}) > 2**steps:
            return False
        for j in range(8):
            left = tuple(i for i in ids if data[i][0][j])
            if len(left) in (0, len(ids)):
                continue
            if can(left, steps-1) and can(tuple(i for i in ids if not data[i][0][j]), steps-1):
                return True
        return False

    cert = {b: -1 for b in raw}
    fixed = None
    for depth in range(9):
        for selection in combinations(range(8), depth):
            labels = defaultdict(set)
            for b, targets in data:
                labels[tuple(b[j] for j in selection)].add(targets)
            for b in raw:
                if cert[b] == -1 and len(raw[b]) == 1 and len(labels[tuple(b[j] for j in selection)]) == 1:
                    cert[b] = depth
            if all(len(v) == 1 for v in labels.values()):
                fixed = depth
                break
        if fixed is not None:
            break
    require(fixed is not None, "projection")
    minimum = next(k for k in range(fixed+1) if can(points, k))
    can.cache_clear()
    require(all((v == -1) == (len(raw[b]) > 1) for b, v in cert.items()), "collision")
    return minimum, fixed, Counter(cert[b] for _, b in group.values())


def run():
    labels = labelings()
    certificates, budgets, hard = Counter(), Counter(), []
    for perm in permutations("1234"):
        name = "".join(perm)+"5"
        for (a, s), group in direct(labels, name).items():
            minimum, fixed, size = solve(group)
            certificates.update(size)
            budgets[minimum, fixed] += 1
            if name == "21435" and (a, s) == ("00000", "00000"):
                require(minimum == fixed == 4, "largest depth")
                for (p, q), (truth, b) in group.items():
                    actual = {v for v, bits in group.values() if bits == b}
                    expected = {0} if b[1] and b[5] else {1} if b[0] or b[1] or b[4] or b[5] else {0, 1}
                    require(actual == expected, "four checks")
                    hard.append((p, q, truth, "".join(str(int(x)) for x in b),
                                 next(iter(actual)) if len(actual) == 1 else "?"))
    for r in rows("depth.csv"):
        budgets[int(r["adaptive"]), int(r["fixed"])] -= int(r["histories"])
    for r in rows("certificates.csv"):
        certificates[int(r["length"])] -= int(r["worlds"])
    require(not any(budgets.values()) and not any(certificates.values()), "distribution")
    require(len(hard) == 100, "hard case")
    write("four.csv", "author source support replies full", hard)
    print("Projected records agree on certificates, adaptive and fixed depth histograms")
    print("Four-comparison rule checked on all 100 worlds of layout 21435 with initial differences")
