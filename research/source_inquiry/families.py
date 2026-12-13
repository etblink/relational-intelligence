"""Compute possible transcripts from the archive, source and visible inputs."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linked_projects"))
from images import ALL, catalog, check, core, table, write


def positions(x):
    while x:
        yield (x & -x).bit_length()-1
        x &= x-1


def first(x):
    return (x & -x).bit_length()-1


def domain():
    past, _, source = catalog()
    small, large = defaultdict(list), defaultdict(list)
    for b in range(512):
        k = core(table(b, 3, 3))
        if k not in past:
            small[k].append(b)
    for y in range(0, 65536, 2):
        large[core(table(y)), core(table(y+1))].append(y)
    keys = sorted(small)
    check(len(keys) == 12, "new question set")
    # Bit j of a profile answers the j-th small capability question.
    profiles = [sum(1 << j for j, k in enumerate(keys) if source[k] >> i & 1)
                for i in range(160)]
    pairs = [(1 << i | 1 << j, profiles[i] | profiles[j])
             for i, j in combinations_with_replacement(range(160), 2)]
    # A set of profiles is another integer, with bit p for reply vector p.
    singles, doubles = {}, {}
    for k in {a for pair in large for a in pair}:
        m = ALL if k in past else source[k]
        single = double = 0
        for i in positions(m):
            single |= 1 << profiles[i]
        for members, profile in pairs:
            if m & members:
                double |= 1 << profile
        singles[k], doubles[k] = single, double
    yes = [sum(1 << v for v in range(4096) if v >> i & 1) for i in range(12)]
    # Each problem is specified by H1 profiles, H2 profiles permitting the
    # old answer and H2 profiles permitting its opposite. The sets overlap.
    cases, examples = Counter(), {}
    for i, b in enumerate(keys):
        for pair, visible in large.items():
            sa = [singles[k] & yes[i] for k in pair]
            both = [doubles[k] & yes[i] for k in pair]
            if bool(sa[0]) == bool(sa[1]) or not all(both):
                continue
            bit = int(bool(sa[1]))
            problem = (sa[bit], both[bit], both[1-bit])
            check(not (problem[0] & ~problem[1]), "lost H1 world")
            cases[problem] += len(small[b])*len(visible)
            examples.setdefault(problem, (i, small[b][0], visible[0], bit))
            if 10 in small[b] and 0x12ee in visible:
                examples[problem] = (i, 10, 0x12ee, bit)
    check(sum(cases.values()) == 834120, "transfer cohort")
    return keys, profiles, yes, cases, examples


def positive(vectors, yes):
    # Every subcollection of possible positive replies remains possible.
    for j, mask in enumerate(yes):
        vectors |= (vectors & mask) >> (1 << j)
    return vectors


def run():
    keys, profiles, yes, cases, examples = domain()
    write("questions.csv", "id pattern single_yes",
          ((i, "/".join(k), sum((p >> i) & 1 for p in profiles)) for i, k in enumerate(keys)))
    print("labelled inputs", sum(cases.values()), "different problems", len(cases))
    print("distinct one and two profiles", len(set(profiles)),
          len({a | b for a in profiles for b in profiles}))
    counts, ambiguity = Counter(), Counter()
    for (one, old, other), n in cases.items():
        seen = old | other
        ambiguity[bool(one & other), bool(old & other), bool(other & ~old)] += n
        for mode in ("none", "positive", "all"):
            h, o, r = ((seen, seen, seen) if mode == "none" else
                       tuple(positive(m, yes) for m in (one, old, other))
                       if mode == "positive" else (one, old, other))
            check(not (old & ~o or other & ~r or one & ~h), "lost truth")
            for status, m in (("fits", seen & h), ("refuted", seen & ~h)):
                for action, z in (("keep", o & ~r), ("reverse", r & ~o), ("open", r & o)):
                    counts[mode, status, action] += (m & z).bit_count()*n
    write("limits.csv", "access one_source keep reverse open",
          ((mode, status, *(counts[mode, status, a] for a in ("keep", "reverse", "open")))
           for mode in ("none", "positive", "all") for status in ("fits", "refuted")))
    print("inputs by H1 collision, H2 collision, possible reversal", sorted(ambiguity.items()))
    print("full profiles weighted by visible inputs",
          sum(n*(o | r).bit_count() for (_, o, r), n in cases.items()))
    for key, (i, b, y, bit) in examples.items():
        if b == 10 and y == 0x12ee:
            h, o, r = key
            print("bridge 10 m12ee", "SA"[bit], "H1, H2 keep, reverse, open",
                  h.bit_count(), (o & ~r).bit_count(), (r & ~o).bit_count(), (o & r).bit_count())
