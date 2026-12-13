"""Use the same source alternative across projects. The missing answer is scored last."""
from collections import Counter, defaultdict
from images import ALL, EVEN, catalog, check, core, images, sources, table, write


def settings(mask):
    # Collapse the two hidden-bit alternatives for each disclosed correction.
    return (mask | (mask >> 1)) & EVEN


def verdict(pair):
    return ("conflict", "S", "A", "ambiguous")[bool(pair[0]) + 2*bool(pair[1])]


def first(mask):
    return (mask & -mask).bit_length()-1


def forecasts(b, y, z, past, added, possible):
    # y and z are always ordered S, A. No truth label enters this function.
    ks = y, z
    pool = tuple(possible[k] for k in ks)
    shared = tuple(possible[b] & m for m in pool)
    return {
        "archive": tuple(k in past for k in ks),
        "template": tuple(k in added for k in ks),
        "trust": tuple(m & 3 for m in shared),
        "pool": pool,
        "linked": shared,
    }


def run():
    past, template, source = catalog()
    added = past | template
    possible = {k: ALL if k in past else source[k] for k in past | set(source)}
    # No unknown key is licensed. Group by *both* completions before counting.
    possible = defaultdict(int, possible)
    small = defaultdict(list)
    for b in range(512):
        small[core(table(b, 3, 3))].append(b)
    targets = defaultdict(list)
    for v in range(0, 65536, 2):
        targets[core(table(v)), core(table(v+1))].append(v)

    scores, corrected, gains = Counter(), Counter(), Counter()
    seen = Counter()
    by_b = []
    example = None
    old = list(sources())
    for b, bridges in small.items():
        if not possible[b]:
            continue
        local = Counter()
        for keys, visible in targets.items():
            policies = forecasts(b, *keys, past, added, possible)
            joint = policies["linked"]
            if not any(joint):
                continue
            n = len(bridges) * len(visible)
            decisions = {k: verdict(v) for k, v in policies.items()}
            seen[decisions["linked"]] += n
            for bit, (y, m) in enumerate(zip(keys, joint)):
                if not m:
                    continue
                local["pairs"] += n
                for name, decision in decisions.items():
                    state = (decision if decision in ("ambiguous", "conflict")
                             else "correct" if decision == "SA"[bit] else "wrong")
                    scores[name, state] += n
                same = settings(m)
                both = same & settings(joint[1-bit])
                count, undecided = same.bit_count()*n, both.bit_count()*n
                corrected["triples"] += count
                if joint[1-bit]:
                    corrected["resolved"] += count-undecided
                    corrected["ambiguous"] += undecided
                else:
                    corrected["preserved"] += count
                    check(not both, "reversed on disclosure")
                if joint[1-bit] or not policies["pool"][1-bit]:
                    continue

                local["gained"] += n
                gains["total"] += n
                check(b not in past, "historical bridge with information")
                if y in past:
                    gains["historical_target"] += n
                elif y in images(b):
                    gains["target_from_bridge"] += n
                elif b in images(y):
                    gains["bridge_from_target"] += n
                else:
                    gains["incomparable"] += n
                    local["incomparable"] += n
                    if len(y) < 4 or len(y[0]) < 4:
                        gains["smaller"] += n
                    if len(y[0]) < 4:
                        gains["fewer_columns"] += n
                priority = (y in past or y in images(b) or b in images(y),
                            len(y[0]) == 4, len(y) == 4, bridges[0], visible[0], bit)
                if example is None or priority < example[0]:
                    other = possible[keys[1-bit]]
                    example = (priority, (bridges[0], visible[0], bit, possible[b].bit_count(),
                                          m.bit_count(), other.bit_count(), first(m), first(other)))
        by_b.append(("/".join(b), len(bridges), possible[b].bit_count(), local["pairs"],
                     local["gained"], local["incomparable"]))

    write("bridges.csv", "core multiplicity sources pairs gained incomparable", by_b)
    states = ("correct", "wrong", "ambiguous", "conflict")
    write("scores.csv", "policy " + " ".join(states),
          ((name, *(scores[name, k] for k in states)) for name in policies))
    print("observable inputs", sum(seen.values()), sorted(seen.items()))
    print("complete pairs", sum(row[3] for row in by_b))
    print("gains", sorted(gains.items()))
    print("correction", sorted(corrected.items()))
    if example:
        b, v, bit, count, matches, other, i, j = example[1]
        print("example", b, f"m{v:04x}", "SA"[bit], "bridge, linked, opposite", count, matches, other)
        print("compatible source", i, f"m{old[i]:04x}", "separate opposite", j, f"m{old[j]:04x}")
    check(not any(scores[k, s] for k in ("linked", "pool") for s in ("wrong", "conflict")),
          "in-domain prediction")
    check(corrected["triples"] == sum(corrected[k] for k in ("resolved", "ambiguous", "preserved")),
          "disclosure counts")
