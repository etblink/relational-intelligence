"""Replay original column arithmetic and interpolate without the Gram recursion."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import sys


def newton(values):
    # Coefficients of binomial(n,k) in increasing k, with trailing zeros.
    row = list(values)
    coefficients = []
    while row:
        coefficients.append(row[0])
        row = [b-a for a, b in zip(row, row[1:])]
    return tuple(coefficients)


def main(folder):
    source = (folder / "fixed52_column_moments.py").read_bytes()
    if sha256(source).hexdigest() != "29f40c0e2651641cdcf71f80f82da53d11b2054bc1b7b31009459b415f15e247":
        raise ValueError("Column source drift")
    code, _ = source.decode().split("# The archive is only opened")
    loop = "for count in range(2, 10):"
    assert code.count(loop) == 1
    # The original loop replaces its dict on each pass.
    code = code.replace(loop, "tables = [columns]\nfor count in range(2, 12):")
    env = {}
    exec(code.rstrip()+"\n    tables.append(columns)\n", env)
    tables = env["tables"]
    assert len(tables) == 11
    groups = defaultdict(list)
    positive = {}
    signatures = {}
    for row in env["all_p"]:
        for p in row:
            # No columns gives a zero Gram matrix.
            values = (int(not any(p)),) + tuple(t.get(p, 0) for t in tables)
            coeff = newton(values)
            assert not any(coeff[sum(p)+1:]) and min(coeff) >= 0
            signatures[p] = coeff
            if values[1]:
                groups[env["degrees"](p)].append(p)
                positive[p] = (values[9], coeff)
    equal = distinct = permuted = 0
    classes = 0
    for rows in groups.values():
        classes += len({positive[p][1] for p in rows})
        for p, q in combinations(rows, 2):
            x, y = positive[p], positive[q]
            if x[1] != y[1]:
                distinct += 1
                assert x[0] != y[0]
                continue
            equal += 1
            assert x[0] == y[0]
            a, b, c, d, e, f = p
            m = ((a, d, e), (d, b, f), (e, f, c))
            if any(q == (m[i][i], m[j][j], m[k][k], m[i][j], m[i][k], m[j][k])
                   for i, j, k in permutations(range(3))):
                permuted += 1
    assert (equal, permuted, distinct) == (3192, 378, 29668)
    assert len(signatures) == 12376 and len(positive) == 3430
    canonical = {(tuple(sorted(env["degrees"](p))), c) for p, (_, c) in positive.items()}
    # Public comparison digest over exact integers. Rows are in tuple order.
    values = [[t.get(p, 0) for t in tables] for p in sorted(signatures)]
    digest = sha256(json.dumps(values).encode()).hexdigest()
    print(json.dumps(dict(canonical_classes=len(canonical), table_sha256=digest, indices=len(signatures), nonzero=len(positive),
                          classes_within_labeled_powers=classes,
                          equal=equal, permuted=permuted, other=equal-permuted,
                          unequal=distinct, columns=list(range(12))),
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main(Path(sys.argv[1]))

