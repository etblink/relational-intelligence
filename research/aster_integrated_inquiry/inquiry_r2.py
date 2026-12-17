"""R2 adapter for R1 finite-world inquiry; no change to the reviewed evaluator."""
from collections import defaultdict
from itertools import combinations

PAIRS = tuple(combinations(range(5), 2))


def parameterized_worlds(parts, reports, xyz, k):
    """Use the R1 partition grammar with an explicit origin fault bound."""
    if len(reports) != 5 or set(reports) - set("01"):
        raise ValueError("expected five binary reports")
    if len(xyz) != 3 or set(xyz) - set("01"):
        raise ValueError("expected three binary companion observations")
    if type(k) is not int or k < 0:
        raise ValueError("fault bound must be a nonnegative integer")
    out = []
    for p in parts:
        if any(p[i] == p[j] and reports[i] != reports[j] for i, j in PAIRS):
            continue
        for link in (0, 1):
            if len({p[i] for i, b in enumerate(reports) if int(b) != link}) > k:
                continue
            if link and xyz != "000":
                continue
            for q in ((0,) if link else (0, 1)):
                out.append((p, link, q))
    return tuple(out)


def answer(w, pair):
    i, j = pair
    return w[0][i] == w[0][j]


def replay(initial, replies):
    if any(pair not in PAIRS or type(bit) is not bool for pair, bit in replies.items()):
        raise ValueError("only exact boolean pair replies are evidence")
    return tuple(w for w in initial if all(answer(w, p) == b for p, b in replies.items()))


def remaining(replies, unavailable):
    unavailable = set(unavailable)
    if unavailable - set(PAIRS) or unavailable.intersection(replies):
        raise ValueError("unavailable pairs must be valid and not retained replies")
    return tuple(p for p in PAIRS if p not in replies and p not in unavailable)


def targets(ws, target):
    return frozenset(target(w) for w in ws)


def inspect(initial, replies, unavailable, target):
    """A missing reply is not a negative reply. Rebuild from retained evidence."""
    ws = replay(initial, replies)
    pairs = remaining(replies, unavailable)
    result = targets(ws, target)
    if not ws:
        return {"status": "contract_incompatible", "values": (), "reason": "empty_fiber", "pair": None}
    if len(result) == 1:
        return {"status": "determined", "values": tuple(sorted(result)), "reason": "singleton", "pair": None}
    cells = defaultdict(list)
    for w in ws:
        cells[tuple(answer(w, p) for p in pairs)].append(w)
    if not any(len(targets(cell, target)) == 1 for cell in cells.values()):
        return {"status": "unresolved", "values": tuple(sorted(result)),
                "reason": "unattainable_with_access", "pair": None}
    choices = []
    for p in pairs:
        a, b = [tuple(w for w in ws if answer(w, p) == bit) for bit in (False, True)]
        if a and b:
            gain = sum(len(x) for x in (a, b) if len(targets(x, target)) == 1)
            choices.append((-gain, p))
    assert choices
    return {"status": "unresolved", "values": tuple(sorted(result)),
            "reason": "query_possible", "pair": min(choices)[1]}


def audit_pairs(narrow_initial, broad_initial, replies, unavailable, target):
    """Optional diagnostic proposals, not automatic queries or a truth guarantee."""
    narrow, broad = replay(narrow_initial, replies), replay(broad_initial, replies)
    pairs = remaining(replies, unavailable)
    if not narrow or len(targets(narrow, target)) != 1:
        return ()
    if not set(narrow).issubset(broad):
        raise ValueError("broader model must contain narrow compatible worlds")
    proposals = []
    for p in pairs:
        a = {answer(w, p) for w in narrow}
        b = {answer(w, p) for w in broad}
        if len(a) == 1 and len(b) == 2:
            proposals.append((p, next(iter(a))))
    return tuple(proposals)
