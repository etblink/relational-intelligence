"""Find a separating tree using only two hypotheses synthesized from history."""
from functools import lru_cache

N = 15
FULL = (1 << N)-1


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def cell(bit):
    # Mask bit 0 is table bit 1. Table bit 0 stays hidden.
    return bit.bit_length()


def shadows(known, extra):
    # At each mask store a bitset of extra tables matched by some known table.
    result = [0]*(FULL+1)
    for n, x in enumerate(extra):
        tag = 1 << n
        for y in known:
            result[FULL ^ ((x ^ y) >> 1)] |= tag
    for bit in bits(FULL):
        for m in range(FULL+1):
            if not m & bit:
                result[m] |= result[m | bit]
    return result


def solve(known, extra):
    extra = sorted(extra)
    all_new = (1 << len(extra))-1
    shadow = shadows(known, extra)
    if not extra or shadow[FULL]:
        raise ValueError("no nonempty separable alternative")
    yes = {b: sum(1 << i for i, x in enumerate(extra) if (x >> 1) & b)
           for b in bits(FULL)}
    fixed, private = [], []
    for k in range(N+1):
        masks = [m for m in range(FULL+1) if m.bit_count() == k]
        best = min(masks, key=lambda m: (shadow[m].bit_count(), m))
        fixed.append((k, len(extra)-shadow[(1 << k)-1].bit_count(),
                      len(extra)-shadow[best].bit_count(), best << 1))
        seen = 0
        for m in masks:
            seen |= all_new ^ shadow[m]
        private.append(seen.bit_count())
    # Even an observer told the true table would fail on some extra at lower cost.
    lower = private.index(len(extra))
    upper = next(k for k, _, hits, _ in fixed if hits == len(extra))

    # hard[d][m] are extras impossible to expose with d more observations,
    # even when each table may use its own best choice of subsequent cells.
    hard = [shadow]
    for d in range(1, upper+1):
        tail = hard[-1]
        new = [0]*(FULL+1)
        for m in range(FULL):
            h = tail[m]
            for b in bits(FULL ^ m):
                h &= tail[m | b]
                if not h:
                    break
            new[m] = h
        hard.append(new)

    @lru_cache(maxsize=90000)
    def action(m, live, d):
        if not live or not live & shadow[m]:
            return 0
        if not d or live & hard[d][m]:
            return -1
        options = []
        for b in bits(FULL ^ m):
            nxt = m | b
            if live & hard[d-1][nxt]:
                continue
            one = live & yes[b]
            zero = live ^ one
            left, right = sorted((zero, one), key=int.bit_count, reverse=True)
            options.append(((live & shadow[nxt]).bit_count(), left.bit_count(), b, left, right))
        for _, _, b, left, right in sorted(options):
            if action(m | b, left, d-1) >= 0 and action(m | b, right, d-1) >= 0:
                return b
        return -1

    trials = []
    for depth in range(lower, upper+1):
        answer = action(0, all_new, depth)
        trials.append((depth, answer >= 0))
        if answer >= 0:
            break
    if answer < 0:
        raise ValueError("fixed upper bound failed")
    tree = {}

    def build(m, positive, live, d):
        b = action(m, live, d)
        if b < 0:
            raise ValueError("unsolved branch")
        tree[m << 1, positive << 1] = cell(b) if b else ("outside" if live else "inside")
        if b:
            one = live & yes[b]
            build(m | b, positive, live ^ one, d-1)
            build(m | b, positive | b, one, d-1)

    build(0, 0, all_new, depth)
    action.cache_clear()
    return tree, fixed, private, trials


def observe(tree, ask):
    mask = passed = 0
    while isinstance(step := tree[mask, passed], int):
        if not 1 <= step <= N or (1 << step) & mask:
            raise ValueError("forbidden or repeated observation")
        mask |= 1 << step
        if ask(step):
            passed |= 1 << step
    return mask, passed, step
