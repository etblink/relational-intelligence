"""Exact planner. Input: a matrix of visible verdicts conditional on faults."""
from functools import lru_cache


def scan(n, k):
    # One hidden categorical value, including a default that cannot be tested.
    # Test exactly the k nondefaults with a different verdict, until a match.
    return n*k-k*(k-1)//2


def shape(diff):
    cols = [sum(((r >> j) & 1) << i for i, r in enumerate(diff)) for j in range(16)]
    return cols[0], tuple(sorted(cols[1:]))


def drop(value, bit):
    return (value & (bit-1)) | ((value >> 1) & -bit)


def choices(h, base, columns):
    # All choices here are made before finding a fault. On that path both
    # defaults remain possible, so the cell (0,0) has relative value zero.
    n = len(columns)+1
    current = h*n
    for j, value in enumerate(columns):
        if j and columns[j-1] == value:
            continue  # interchangeable physical locations
        child = solve(h, base, columns[:j]+columns[j+1:])
        k = value.bit_count() if not value & 1 else h-value.bit_count()
        yield current+child[0]+scan(h, k), 1+child[1], "copy", j
    for i in range(1, h):
        bit = 1 << i
        k = sum(bool(v & bit) != bool(base & bit) for v in columns)
        compressed = tuple(sorted(drop(v, bit) for v in columns))
        child = solve(h-1, drop(base, bit), compressed)
        yield current+child[0]+scan(n, k), 1+child[1], "code", i


@lru_cache(maxsize=160000)
def solve(h, base, columns):
    if not base and not any(columns):
        return 0, 0, "stop", 0
    return min(choices(h, base, columns))


def start(base, columns):
    best = solve(5, base, columns)[0]
    if not best:
        return "stop"
    possible = {kind for cost, _, kind, _ in choices(5, base, columns) if cost == best}
    return "either" if len(possible) == 2 else possible.pop()


def schedule(diff):
    # Describe the entire adaptive tree as one list of tests in the absence
    # of a match, plus the conditional tests after each first match.
    remaining_rows, remaining_cols = list(range(5)), list(range(1, 16))
    path = []
    while True:
        def column(j):
            return sum(((diff[i] >> j) & 1) << t for t, i in enumerate(remaining_rows))
        named = sorted((column(j), j) for j in remaining_cols)
        _, _, kind, idx = solve(len(remaining_rows), column(0), tuple(v for v, _ in named))
        if kind == "stop":
            return tuple(path)
        if kind == "copy":
            j = named[idx][1]
            remaining_cols.remove(j)
            after = tuple(i for i in remaining_rows[1:] if (diff[i] ^ diff[0]) >> j & 1)
            path.append((kind, j, after))
        else:
            i = remaining_rows.pop(idx)
            after = tuple(j for j in remaining_cols if (diff[i] >> j ^ diff[i]) & 1)
            path.append((kind, i, after))


def evaluate(path, diff, compare, calibrate):
    # Access the two stipulated channels only through yes/no callbacks.
    for kind, location, after in path:
        if kind == "copy" and compare(location):
            for i in after:
                if calibrate(i):
                    return (diff[i] >> location) & 1
            return (diff[0] >> location) & 1
        if kind == "code" and calibrate(location):
            for j in after:
                if compare(j):
                    return (diff[location] >> j) & 1
            return diff[location] & 1
    return 0
