"""Four anonymous types. Use the Gram entries and at most one extra count."""
from itertools import product


# Pack one count per observed edge in base eight. No digit exceeds four.
# Entries not observed are omitted from slots and left at zero.
def candidates(slots, diagonal, row):
    found = []
    d = diagonal
    while len(found) < 4:
        m = 4-len(found)
        same = 0
        for slot in slots:
            n = d // slot & 7
            if n == m:
                same |= slot
            elif n and (n == 1 or n == m-1):
                # The row gives the profile of the unique match or its
                # complement, after subtracting columns already recovered.
                part = row(slot)
                for old in found:
                    if old & slot:
                        part -= old
                p = part if n == 1 else d-part
                found.append(p)
                d -= p
                break
        else:
            if m*same == d:
                return [tuple(sorted(found+[same]*m))], ()
            # Only the four-type, all-balanced case can reach here.
            if m != 4:
                raise ValueError("incompatible diagonal")
            break

    # A balanced edge partitions four types into two pairs. Within one
    # direction every edge has either the same pair or its complement.
    waiting = (d >> 1) & sum(slots)
    directions, pivots = [], []
    while waiting:
        anchor = waiting & -waiting
        dots = row(anchor)
        other = waiting & dots          # intersection one
        parallel = waiting ^ other
        identical = parallel & (dots >> 1)
        directions.append((parallel ^ identical, identical))
        pivots.append(anchor)
        waiting = other
    r = len(pivots)
    if r > 3:
        raise ValueError("too many balanced directions")
    options = []
    for parity in range(2 if r == 3 else 1):
        panel = []
        for pattern in product((0,1), repeat=r):
            if r == 3 and sum(pattern) % 2 != parity:
                continue
            p = same + sum(pair[b] for pair,b in zip(directions,pattern))
            panel.extend([p]*(2 if r == 1 else 1))
        options.append(tuple(sorted(panel)))
    return options, tuple(pivots)


def feasible(edges, slots, panel):
    # Only enforce transitivity on known comparisons. Distinct connected
    # components may be assigned fresh identities.
    for p in panel:
        ids = list(range(1+max(max(e) for e in edges)))
        for (i,j), slot in zip(edges,slots):
            if p & slot:
                a,b = ids[i],ids[j]
                ids = [a if z == b else z for z in ids]
        if any(ids[i] == ids[j] and not p & slot for (i,j),slot in zip(edges,slots)):
            return False
    return True


def recover(edges, slots, diagonal, row, ask):
    # The promise is that at least one completion exists.
    options, pivots = candidates(slots, diagonal, row)
    if len(options) == 1:
        return options[0]
    possible = [p for p in options if feasible(edges, slots, p)]
    if len(possible) == 1:
        return possible[0]
    if len(possible) != 2:
        raise ValueError("no consistent profile")
    return possible[ask(pivots)]
