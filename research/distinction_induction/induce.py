"""Learner. Input is a yes/no callback on small panels. No role-count features."""
from itertools import product

LIMIT = 4
BUDGET = 9


def key(p):
    return len(p) * len(p[0]), len(p), p


def show(p):
    return "/".join(p)


def transpose(p):
    return tuple("".join(c) for c in zip(*p))


def moves(p, direction, budget):
    # Adjacent exchange and rotation generate all permutations.
    h, w = len(p), len(p[0])
    if h > 1:
        yield p[1:] + p[:1]
        yield (p[1], p[0]) + p[2:]
        # Deletion is reversible only for identical copies.
        if direction == "down" or p[0] == p[1]:
            yield p[1:]
    if h < LIMIT and (h+1)*w <= budget:
        if direction == "up":
            for row in product("SA", repeat=w):
                yield ("".join(row),) + p
        else:
            yield (p[0],) + p


def images(start, direction, budget, visited):
    """Close under permitted transformations, or take inverse images for a no."""
    pending = [p for p in start if p not in visited]
    visited.update(pending)
    while pending:
        p = pending.pop()
        for q in moves(p, direction, budget):
            if q not in visited:
                visited.add(q)
                pending.append(q)
        for t in moves(transpose(p), direction, budget):
            q = transpose(t)
            if q not in visited:
                visited.add(q)
                pending.append(q)


def small_order():
    # Quotient by reversible operations only, without any labels.
    panels = set()
    for h, w in product(range(1, LIMIT+1), repeat=2):
        if h*w <= BUDGET:
            for bits in product("SA", repeat=h*w):
                panels.add(tuple("".join(bits[i:i+w]) for i in range(0, h*w, w)))
    size = len(panels)
    reps = set()
    while panels:
        first = min(panels, key=key)
        orbit = set()
        images([first], "both", BUDGET, orbit)
        if not orbit <= panels:
            raise ValueError("overlapping equivalence classes")
        reps.add(first)
        panels -= orbit
    lower = {}
    for p in reps:
        seen = set()
        images([p], "down", BUDGET, seen)
        lower[p] = reps & seen
    upper = {q: {p for p in reps if q in lower[p]} for q in reps}
    return size, lower, upper


def acquire(order, budget, ask, active=True):
    _, down, up = order
    eligible = {p for p in down if key(p)[0] <= budget}
    unknown = set(eligible)
    labels, trace = {}, []
    while unknown:
        def priority(p):
            a, b = len(unknown & down[p]), len(unknown & up[p])
            return -min(a, b), -(a+b), key(p)
        q = min(unknown, key=priority if active else key)
        yes = ask(q)
        implied = (down[q] if yes else up[q]) & eligible
        if any(p in labels and labels[p] != yes for p in implied):
            raise ValueError("inconsistent evidence")
        trace.append((q, yes, len(unknown & implied)))
        labels.update({p: yes for p in implied})
        unknown -= implied
    return labels, trace


def boundary(order, labels):
    _, down, up = order
    return {p: yes for p, yes in labels.items()
            if not any(q != p and labels.get(q) == yes
                       for q in (up[p] if yes else down[p]))}


def expand(labels, budget, positive, negative):
    """Increasing evidence sizes. Keep all consequences up to four by four."""
    for allowed, direction, known in ((True, "down", positive), (False, "up", negative)):
        additions = [p for p, value in labels.items() if value == allowed and key(p)[0] == budget]
        images(additions, direction, LIMIT**2, known)
    if not positive.isdisjoint(negative):
        raise ValueError("contradictory classification")


def predict(visible, rejected):
    # Input is fifteen outcomes in row-major order, excluding the upper left.
    if len(visible) != 15:
        raise ValueError("expected just the visible cells")
    return "".join(t for t in "AS" if
                   (t+visible[:3], visible[3:7], visible[7:11], visible[11:]) not in rejected)
