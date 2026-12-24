"""RI-WD-16. Python 3.12. Only execute reviewed, pinned source prefixes."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
import json
from math import comb, prod
from pathlib import Path
import sys

PINS = {
    "fixed52_column_moments.py": "29f40c0e2651641cdcf71f80f82da53d11b2054bc1b7b31009459b415f15e247",
    "audit_mgf_integral.py": "336d207a07bfec2bc33c2ba476d79b1ebd2ec83d4893da79f35e7be4acc9d6ad",
}
EDGES = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))
Q = (0, 0, 0, 2, 0, 0)
PARTNER = (1, 1, 0, 0, 0, 0)
BAD = (2, 0, 0, 0, 0, 0)


def prefix(folder, name, marker):
    path = folder / name
    data = path.read_bytes()
    if sha256(data).hexdigest() != PINS[name]:
        raise ValueError("Source drift: " + name)
    source, tail = data.decode().split(marker)
    assert source and tail
    env = {"__file__": str(path), "print": lambda *args, **kwargs: None}
    exec(compile(source, str(path), "exec"), env)
    return env


def powers(p):
    counts = [0, 0, 0]
    for (i, j), n in zip(EDGES, p, strict=True):
        counts[i] += n
        counts[j] += n
    return tuple(counts)


def predict(domain, removed):
    # With at least two columns, put the removed term into one and
    # the entire residual into another. All other columns can be empty.
    return {p for p in domain if all(k % 2 == 0 for k in powers(p))
            and any(all(x >= y for x, y in zip(p, q)) for q in removed)}


def rebuild(folder, removed):
    # No use of withdrawn values, including in the support test.
    env = prefix(folder, "fixed52_column_moments.py", "nonzero = [[")
    assert env["CAP"] == 11
    rows = env["all_p"]
    env["nonzero"] = [[(p, env["one_column"](p)) for p in row
                       if p not in removed and env["one_column"](p)] for row in rows]
    first = dict(item for row in env["nonzero"] for item in row)
    # Keep output addresses defined even when a source term has been omitted.
    domain = [p for row in rows for p in row if all(k % 2 == 0 for k in powers(p))]
    layers = [{p: first.get(p, 0) for p in domain}]
    for _ in range(8):
        prior = layers[-1]
        layers.append({p: sum(w * prior[r] for r, w in env["splits"](p))
                       for p in domain})
    env["splits"].cache_clear()
    return layers, [p for row in rows for p in row]


def selective(layers, affected, donor):
    # Use the retained partial sums and patch only the predicted cone.
    # Rebuild splits from addresses, without the original split cache.
    layers[0][Q] = layers[0][donor]
    by_degree = defaultdict(list)
    for q, value in layers[0].items():
        by_degree[sum(q)].append((q, value))
    for p in affected:
        terms = []
        for n in range(sum(p)+1):
            for q, value in by_degree[n]:
                if all(a <= b for a, b in zip(q, p)):
                    r = tuple(b-a for a, b in zip(q, p))
                    terms.append((r, value * prod(comb(b, a) for a, b in zip(q, p))))
        # Save each split list for use in every affected layer.
        yield p, terms


def repair(layers, affected, donor):
    copy = [row.copy() for row in layers]
    splits = dict(selective(copy, affected, donor))
    for last, current in zip(copy, copy[1:]):
        for p, terms in splits.items():
            current[p] = sum(weight * last[r] for r, weight in terms)
    return copy

def determinant(folder, domain):
    # The archived prefix has no column input.
    env = prefix(folder, "audit_mgf_integral.py", "\nG=T\n")
    assert env["cap"] == 11
    return {p: env["gram_moment"](p) for p in domain}


def pairs(first, final):
    groups = defaultdict(list)
    for p in first:
        groups[powers(p)].append(p)
    counts = Counter()
    witness = {}
    for group in groups.values():
        assert len({first[p] for p in group}) == 1
        for p, q in combinations(group, 2):
            eq = final[p] == final[q]
            related = q in orbit(p)
            assert not related or eq
            key = "permuted" if related else ("other_equal" if eq else "unequal")
            counts[key] += 1
            if key not in witness:
                witness[key] = [p, q, final[p], final[q]]
    return dict(classes=len(groups), counts=counts, first_examples=witness)


def orbit(p):
    out = set()
    for perm in permutations(range(3)):
        out.add(tuple(p[EDGES.index(tuple(sorted((perm[i], perm[j]))))]
                      for i, j in EDGES))
    return out


def compare(domain, predicted, partial, full):
    actual = {p for p in domain if full.get(p, 0) != partial.get(p, 0)}
    assert actual == predicted
    return dict(affected=len(actual), unchanged=len(domain)-len(actual),
                affected_by_degree=Counter(map(sum, actual)),
                index_sha256=sha256(json.dumps(sorted(actual)).encode()).hexdigest())


def main(folder):
    partial, domain = rebuild(folder, {Q})
    assert len(domain) == len(set(domain)) == 12376
    assert len(partial[0]) == 3430
    same = {p for p in domain if powers(p) == powers(Q)}
    assert same == {Q, PARTNER}
    cone = predict(domain, {Q})
    restored = repair(partial, cone, PARTNER)
    bad = repair(partial, cone, BAD)
    family, _ = rebuild(folder, same)
    family_cone = predict(domain, same)
    mgf = determinant(folder, domain)
    full, _ = rebuild(folder, set())
    assert restored == full
    assert all({p for p in layer if layer[p] != other[p]} == expected
               for data, expected in ((partial, cone), (family, family_cone))
               for layer, other in zip(full[1:], data[1:]))
    for p, (scale, value) in mgf.items():
        j = restored[-1].get(p, 0)
        assert value == Fraction(j, 2**sum(p))
        assert scale == (tuple(k//2 for k in powers(p)) if j else None)
    a, b = full[0], full[-1]
    assert a[Q] == a[PARTNER] == 1 and (b[Q], b[PARTNER]) == (9, 81)
    print(json.dumps(dict(
        sources=PINS, domain=len(domain), nonzero=len(b), removed=Q,
        partner=PARTNER, shared_removal=sorted(same),
        one_column_scaled=[a[Q], a[PARTNER]], nine_columns_scaled=[b[Q], b[PARTNER]],
        single=compare(domain, cone, partial[-1], b),
        shared=compare(domain, family_cone, family[-1], b),
        wrong_donor=BAD, wrong=compare(domain, cone, bad[-1], b),
        matched_after_repair=len(domain), determinant_matches=len(mgf),
        refreshed_cells=1+8*len(cone), full_nonzero_cells=9*len(b),
        transfer=pairs(a, b)), indent=2, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main(Path(sys.argv[1]))

