"""Only the archive of past pass/fail decisions enters here."""
from itertools import product

ALL = 65535


def images(height, width, bits):
    """Every four-by-four image of this project under the stated prior."""
    for rows in product(range(height), repeat=4):
        for cols in product(range(width), repeat=4):
            yield sum(((bits >> (i*width+j)) & 1) << (4*a+b)
                      for a, i in enumerate(rows) for b, j in enumerate(cols))


def least(history):
    known, curve = set(), []
    for h, w, bits in history:
        known.update(images(h, w, bits))
        curve.append(len(known))
    return known, curve


def axes():
    for scale in (4, 1):
        offsets = range(0, 4*scale, scale)
        values = [sum(((x >> i) & 1) << (4//scale*i) for i in range(4))
                  for x in range(16)]
        yield offsets, values


def sources(word):
    # If two whole rows agree, either might have been overwritten by
    # copying the other. Undo that step with any row. Also do columns.
    for offsets, values in AXES:
        for i in offsets:
            row = (word >> i) & values[-1]
            if any(j != i and (word >> j) & values[-1] == row for j in offsets):
                rest = word & ~(values[-1] << i)
                for v in values:
                    yield rest | (v << i)


AXES = tuple(axes())


def rival(known):
    # These outsiders would change at least one single-entry answer set.
    forbidden = {w ^ (1 << j) for w in known for j in range(16)} - known
    unconstrained = ALL+1-len(forbidden)
    pending = list(forbidden)
    while pending:
        for w in sources(pending.pop()):
            if w not in forbidden:
                forbidden.add(w)
                pending.append(w)
    if forbidden & known:
        raise ValueError("history is not closed")
    return set(range(ALL+1))-forbidden, unconstrained
