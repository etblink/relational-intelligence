"""Decide under partial correspondence and choose a guaranteed recheck."""


def union(cells):
    value = 0
    for cell in cells:
        value |= cell
    return value


def decisive(candidates, positives):
    return not (candidates & positives and candidates & ~positives)


def with_reply(candidates, fact, reply):
    return candidates & (fact if reply else ~fact)


def guarantees(candidates, positives, fact):
    return (decisive(candidates & fact, positives)
            and decisive(candidates & ~fact, positives))


def check_for(candidates, positives, available, masks):
    if decisive(candidates, positives):
        return None
    return next((i for i in available if guarantees(candidates, positives, masks[i])), None)


def inquiry(cells, positives, available, masks):
    # The designated second calibration panel uniquely identifies each
    # still feasible map. Its possible replies index these branches.
    combined = union(cells.values())
    archive = check_for(combined, positives, available, masks)
    branches = {i: check_for(c, positives, available, masks) for i,c in cells.items()}
    identifies = all(decisive(c, positives) for c in cells.values())
    cal_first = all(decisive(c, positives) or branches[i] is not None for i,c in cells.items())
    archive_first = next((fact for fact in available
                          if all(guarantees(c, positives, masks[fact]) for c in cells.values())), None)
    return archive, identifies, cal_first, archive_first, branches


def permanent(candidates, positives, available, masks):
    # Return all possible worlds whose full archive transcript still
    # matches another world with the opposite answer, under a fixed map.
    if decisive(candidates, positives):
        return 0
    cells = [candidates]
    for index in available:
        mask = masks[index]
        cells = [branch for cell in cells for branch in (cell & mask, cell & ~mask) if branch]
    return union(cell for cell in cells if not decisive(cell, positives))
