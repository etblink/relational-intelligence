"""Which rule applies at cell 00? All inputs are generated from PLAN.md."""
import csv
from collections import Counter, defaultdict
from itertools import combinations, product

CELLS = tuple(range(1, 16))  # visible cells, indexed by 4*reviewer + topic
FIRST = 5  # 11
VISIBLE = 65534
NAMES = ("all_S", "all_A", "reviewer", "topic", "checker", "one_A", "one_S")
SEPARATE = (1, 2, 3, 4, 5, 8, 10, 12, 15)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def bit(w, q):
    return (w >> q) & 1


def axes(w):
    rows = [(w >> (4*i)) & 15 for i in range(4)]
    cols = [(w >> j) & 0x1111 for j in range(4)]
    return rows, cols


def structure(w):
    """Use only the partitions into identical rows and identical columns."""
    rows, cols = axes(w)
    r, c = len(set(rows)), len(set(cols))
    if max(r, c) > 2:
        return None
    if r == c == 1:
        return bit(w, 0)
    if c == 1:
        return 2
    if r == 1:
        return 3
    i = next(k for k in range(4) if rows[k] != rows[0])
    j = next(k for k in range(4) if cols[k] != cols[0])
    count = sum(bit(w, q) for q in (0, 4*i, j, 4*i+j))
    return {2: 4, 1: 5, 3: 6}[count]


def latent_type(g):
    """Entries of g are ordered 00,01,10,11."""
    if len(set(g)) == 1:
        return g[0]
    if g[0] == g[1] and g[2] == g[3]:
        return 2
    if g[0] == g[2] and g[1] == g[3]:
        return 3
    return {1: 5, 2: 4, 3: 6}[sum(g)]


def generate_reference():
    """Generate from all labeled models, including unused roles."""
    models, hidden = {}, defaultdict(set)
    count = 0
    for r, c, g in product(product((0, 1), repeat=4), repeat=3):
        count += 1
        w = sum(g[2*x+y] << (4*i+j) for i, x in enumerate(r) for j, y in enumerate(c))
        latent = latent_type(g)
        hidden[w].add(latent)
        if w in (0, 65535):
            effect = int(w != 0)
        elif len(set(r)) == 1:
            effect = 3
        elif len(set(c)) == 1:
            effect = 2
        else:
            effect = latent
        check(models.setdefault(w, effect) == effect, (w, effect))
    check(count == 4096, count)
    return models, hidden


def outcomes(tables, worlds):
    # A set of jointly possible (rule at 00, effective structure) pairs.
    return {(w & 1, tables[w]) for w in worlds}


def flags(labels):
    return (len({t for t, _ in labels}) == 1,
            len({g for _, g in labels}) == 1, len(labels) == 1)


def encode(labels):
    return "|".join("SA"[t] + str(g) for t, g in sorted(labels)) or "invalid"


def old_xor(obs):
    """Fit a checkerboard, allowing a dimension to be constant."""
    target = bit(obs, 1) ^ bit(obs, 4) ^ bit(obs, 5)
    w = obs | target
    if all(bit(w, 4*i+j) == bit(w, 4*i) ^ bit(w, j) ^ target
           for i in range(4) for j in range(4)):
        return target
    return None


def full_observations(tables, oracle):
    # The oracle corrupts complete legal worlds. The solver repairs observations.
    with open("observations.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("errors", "visible_mask", "joint_options"))
        for errors in (0, 1):
            ref = defaultdict(set)
            for w, form in oracle.items():
                ref[w & VISIBLE].add((w & 1, form))
                if errors:
                    for q in CELLS:
                        ref[(w ^ (1 << q)) & VISIBLE].add((w & 1, form))
            stats = Counter()
            # Exhaustively check even the transcripts that have no explanation.
            repairs = [0] + ([1 << q for q in CELLS] if errors else [])
            for obs in range(0, 65536, 2):
                worlds = [v for delta in repairs for v in (obs ^ delta, (obs ^ delta) | 1)
                          if v in tables]
                possible = outcomes(tables, worlds)
                check(possible == ref.get(obs, set()), (obs, errors, possible))
                if not possible:
                    stats["invalid"] += 1
                    continue
                writer.writerow((errors, f"m{obs:04x}", encode(possible)))
                t, g, joint = flags(possible)
                stats["valid"] += 1
                stats["both"] += joint
                stats["rule_only"] += t and not g
                stats["form_only"] += g and not t
                stats["neither"] += not t and not g
                if errors:
                    continue
                core = {bit(obs, i) for i in CELLS if i >= 4 and i % 4}
                check(len(core) == 1 or t, ("nonconstant interior", obs))
                stats["nonconstant_core"] += len(core) > 1
                previous = old_xor(obs)
                if previous is None:
                    stats["xor_reject"] += 1
                elif not t:
                    stats["xor_overconfident"] += 1
                else:
                    stats["xor_wrong"] += previous != worlds[0] & 1
                    stats["xor_correct"] += previous == worlds[0] & 1
                if t:
                    outsider = worlds[0] ^ 1
                    check(outsider not in tables, outsider)
                    stats["three_roles_can_reverse"] += max(len(set(v)) for v in axes(outsider)) <= 3
            check(stats["valid"] + stats["invalid"] == 32768, stats)
            print("full", errors, dict(sorted(stats.items())))


def partition(candidates, q):
    return [w for w in candidates if not bit(w, q)], [w for w in candidates if bit(w, q)]


def pick(tables, candidates, available):
    def score(q):
        left, right = partition(candidates, q)
        a = Counter((w & 1, tables[w]) for w in left)
        b = Counter((w & 1, tables[w]) for w in right)
        split = len(left) * len(right)
        return split - sum(n*b[key] for key, n in a.items()), split, -q
    return max(available, key=score)


def adaptive(tables, oracle):
    """Branch on both replies. Only compatible tables and past queries are visible."""
    totals, costs = Counter(), Counter()
    with open("questions.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("questions_and_replies", "worlds", "joint_options"))

        def visit(candidates, trace):
            available = [i for i in CELLS if i not in dict(trace)]
            labels = outcomes(tables, candidates)
            if len(trace) < 9 and len(labels) > 1:
                q = FIRST if not trace else pick(tables, candidates, available)
                left, right = partition(candidates, q)
                if left and right:
                    for reply, child in enumerate((left, right)):
                        visit(child, trace + [(q, reply)])
                    return
            check(trace[0][0] == FIRST and len(set(dict(trace))) == len(trace) <= 9
                  and all(q in CELLS for q, _ in trace), trace)
            visible = sum(1 << q for q, _ in trace)
            responses = sum(v << q for q, v in trace)
            actual = {w for w in oracle if w & visible == responses}
            check(actual == set(candidates) and labels == outcomes(oracle, actual), trace)
            for w in candidates:
                costs[w] += 1
            for key, known in zip(("rule", "form", "joint"), flags(labels)):
                totals[key] += len(candidates) * known
            totals["leaves"] += 1
            totals["questions"] += len(candidates) * len(trace)
            sequence = " ".join(f"{q//4}{q%4}{'SA'[v]}" for q, v in trace)
            writer.writerow((sequence, len(candidates), encode(labels)))

        visit(list(tables), [])
    check(costs == Counter(tables.keys()), "duplicate or missing world")
    print("adaptive", dict(totals))


def fixed(tables):
    """One vote per distinct table. Preselect all questions before any reply."""
    best, count = [0, 0, 0], 0
    with open("fixed.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("mask", "rule", "form", "joint"))
        for subset in combinations([q for q in CELLS if q != FIRST], 8):
            mask = sum(1 << q for q in (*subset, FIRST))
            groups = defaultdict(list)
            for w in tables:
                groups[w & mask].append(w)
            score = [0, 0, 0]
            for group in groups.values():
                for i, known in enumerate(flags(outcomes(tables, group))):
                    score[i] += len(group) * known
            if mask == sum(1 << q for q in SEPARATE):
                print("previous layout", score)
            writer.writerow((f"m{mask:04x}", *score))
            best = list(map(max, best, score))
            count += 1
    check(count == 3003, count)
    print("best fixed by metric", best, "schedules", count)


def run():
    ref, hidden = generate_reference()
    tables = {w: typ for w in range(65536) if (typ := structure(w)) is not None}
    check(tables == ref, "table membership or classification disagreement")
    print("tables", len(tables), "by form", dict(Counter(NAMES[t] for t in tables.values())))
    print("possible hidden forms after entire table", dict(Counter(map(len, hidden.values()))))
    full_observations(tables, ref)
    adaptive(tables, ref)
    fixed(tables)


if __name__ == "__main__":
    run()
