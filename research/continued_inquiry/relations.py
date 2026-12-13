"""Follow-up. Only test combinations actually restricted by surviving records."""
from collections import Counter, defaultdict
from itertools import combinations
from functools import lru_cache
from study import history, replay, write, code, check
from continuation import VISIBLE, bits


@lru_cache(maxsize=32768)
def relation(free, records):
    # Return width, positions, supported patterns. Width zero means no test.
    if len(records) == 1 << free.bit_count():
        return 0, (), ()
    for k in range(1, free.bit_count()+1):
        best = None
        for group in combinations(bits(free), k):
            mask = sum(group)
            values = {x & mask for x in records}
            if len(values) < 1 << k and (best is None or len(values) < len(best[1])):
                best = group, values
        if best:
            return k, best[0], tuple(sorted(best[1]))
    raise ValueError("missing restriction")


def test(free, records, cap, answer):
    trace = []
    while records:
        k, group, allowed = relation(free, records)
        if not k or k > cap:
            break
        b = group[0]
        check(b & free and b != 1, "hidden or repeated")
        value = answer(b)
        trace.append((group, allowed, value))
        free ^= b
        records = tuple(x & free for x in records if x & b == value)
    return not records, trace


def submasks(mask):
    a = mask
    while True:
        yield a
        if not a:
            break
        a = (a-1) & mask


def question(b):
    i, j = divmod(b.bit_length()-1, 4)
    return f"{i}{j}"


def describe(trace):
    out = []
    for group, allowed, value in trace:
        possible = ["".join("A" if x & b else "S" for b in group) for x in allowed]
        out.append(("+".join(map(question, group)), "|".join(possible), "A" if value else "S"))
    return out


def run():
    p = history()
    all_records = {x & VISIBLE for x in p}
    k, group, values = relation(VISIBLE, tuple(sorted(all_records)))
    print("before any reply", k, tuple(map(question, group)), len(values), "of", 1 << k)
    relation.cache_clear()
    stats, widest, samples, static = Counter(), {}, {}, Counter()
    scores = {cap: Counter() for cap in (1, 2, 3, 15)}
    for (m, a), tables in sorted(replay().items()):
        free = VISIBLE ^ m
        records = tuple(sorted(x & free for x in all_records if x & m == a))
        for used in submasks(free):
            partition = defaultdict(list)
            for x in records:
                partition[x & used].append(x & ~used)
            for passed, surviving in partition.items():
                width, _, _ = relation(free ^ used, tuple(surviving))
                stats[used.bit_count(), width] += 1
                if width > widest.get(used == 0, (0,))[0]:
                    widest[used == 0] = width, code(m | used), code(a | passed)
        projections = [(s, {v & s for v in records})
                       for s in sorted(submasks(free), key=int.bit_count)]
        for w in tables:
            if w & VISIBLE not in all_records:
                minimum = next(s.bit_count() for s, patterns in projections if w & s not in patterns)
                static[minimum] += 1
            else:
                minimum = 0
            for cap, count in scores.items():
                hit, trace = test(free, records, cap, lambda b: b & w)
                check(not hit or minimum > 0, "unsafe")
                count["exposed"] += hit
                count["cost"] += len(trace)
                count["on_p"] += len(trace) if w in p else 0
                count["max"] = max(count["max"], len(trace))
                if minimum and not hit:
                    samples.setdefault(("miss", cap), (code(m), code(a), code(w), minimum, trace))
                if hit and minimum > cap:
                    samples.setdefault(("gain", cap), (code(m), code(a), code(w), minimum, trace))
            if (m, a, w) == (0x46fe, 0x0298, 0x0a98):
                samples["illustration", 15] = code(m), code(a), code(w), minimum, trace
    print("width at stops", sorted((k, n) for (d, k), n in stats.items() if d == 0))
    print("widest", widest)
    print("static minimum", sorted(static.items()))
    write("widths.csv", "additional_known width transcripts",
          ((d, k, n) for (d, k), n in sorted(stats.items())))
    data = []
    print("limit static_ceiling exposed replies replies_on_P worst")
    for cap, c in scores.items():
        ceiling = sum(n for k, n in static.items() if k <= cap)
        row = ("all" if cap == 15 else cap, ceiling, c["exposed"], c["cost"], c["on_p"], c["max"])
        print(*row)
        data.append(row)
    write("relations.csv", "limit static_ceiling exposed replies replies_on_P worst", data)
    check(scores[15]["exposed"] == sum(static.values()), "incomplete unrestricted")
    for key, (m, a, x, k, trace) in sorted(samples.items()):
        print(key, m, a, x, "static minimum", k, describe(trace))


if __name__ == "__main__":
    run()
