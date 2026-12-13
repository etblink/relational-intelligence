"""Retain concrete parent choices for challenge, revision and non-identification."""
from itertools import combinations_with_replacement
from audit import data, require, parents
from families import domain, first, table, write
from inquiry import design, observe, leaves
from reference import location


def run():
    keys, _, yes, cases, examples = domain()
    variants, small, large = data()
    original = list(parents())
    answer = next(p for p, x in examples.items() if x[1:3] == (95, 0x336c))
    strategy = design(answer, yes)["decide_adaptive"][0]
    outcomes = {reply:(m, status, action) for reply, m, status, action in leaves(answer, yes, strategy)}
    print("bridge 95 m336c policy", strategy)
    recorded = {}
    collision = next(p for p in cases if p[0] & p[2])
    _, b, y, bit = examples[collision]
    common = first(collision[0] & collision[2])
    print("collision", b, f"m{y:04x}", "old", "SA"[bit], "signature", common)

    def allowed(i, j, n, x):
        if n == 4:
            return bool((large[i] | large[j]) >> x & 1)
        return any(m >> x & 1 and (small[i] | small[j]) >> k & 1 for k, m in enumerate(variants))

    for i, j in combinations_with_replacement(range(160), 2):
        profile = small[i] | small[j]
        if allowed(i, j, 3, 95):
            for t in (0, 1):
                if not allowed(i, j, 4, 0x336c+t):
                    continue
                replies = observe(strategy, lambda q: (profile >> q) & 1)
                m, status, action = outcomes[replies]
                require(m >> profile & 1 and (i != j or status == "fits"), "witness fit")
                require(action == "open" or (action == "keep") == bool(t), "witness truth")
                row = (replies, status, action, "SA"[t])
                if row not in recorded or i == j:
                    recorded[row] = (i, j, profile)
        if profile == common and allowed(i, j, 3, b):
            if i == j and allowed(i, j, 4, y+bit):
                recorded.setdefault("single", (i, j, common))
            if allowed(i, j, 4, y+1-bit):
                recorded.setdefault("opposite", (i, j, common))
        if all(allowed(i, j, 3, u) for u in (10, 84, 239)):
            require(not allowed(i, j, 4, 0x12de), "old answer survived")
            if allowed(i, j, 4, 0x12df):
                recorded.setdefault("ordinary", (i, j, profile))

    # Why the observed reversal follows with two slots, using the labelled
    # families already built above. Count unordered pairs, allowing repeats.
    def supports(k):
        if k < 512:
            return {i for i in range(160) if allowed(i, i, 3, k)}
        return {i for i in range(160) if allowed(i, i, 4, k)}

    b0, c0, d0, s0, a0 = map(supports, (10, 84, 239, 0x12de, 0x12df))
    require(not (c0 & d0 or s0 & c0 or s0 & d0), "pairwise incompatibility")
    for reports in ([b0], [b0, c0], [b0, c0, d0]):
        for label, target in (("S", s0), ("A", a0)):
            one = len(target.intersection(*reports))
            two = sum(all(i in t or j in t for t in [target, *reports])
                      for i, j in combinations_with_replacement(range(160), 2))
            print("reports", len(reports), label, "one", one, "pairs", two)
    for k, v in recorded.items():
        print(k, v)
    require(all(k in recorded for k in ("ordinary", "opposite", "single")), "missing construction")
    i, j, _ = recorded["ordinary"]
    for n, target in ((3, 10), (3, 84), (3, 239), (4, 0x12df)):
        a = i if allowed(i, i, n, target) else j
        print(target, "parent", a, "map", location(original[a], n, target))

    # The broad-source answer S to the previous three-report example
    # already contains its A alternative as a repetition of columns.
    s = table(54)
    require(tuple("".join(row[j] for j in (1, 1, 2, 3)) for row in s) == table(55),
            "repetition does not produce A")
    print("m0036 S generates A by repeating column 1")
