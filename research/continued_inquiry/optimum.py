"""Exact minimum mean cost by relabeling rows and columns while fixing 00."""
from itertools import permutations, product


def symmetries():
    orders = [(0, *v) for v in permutations((1, 2, 3))]
    for rows, cols, swap in product(orders, orders, (False, True)):
        perm = []
        for t in range(1, 16):
            i, j = divmod(t, 4)
            a, b = rows[i], cols[j]
            perm.append(1 << ((4*b+a if swap else 4*a+b)-1))
        yield tuple(perm)


def indexing(maps):
    # Each representative is the least observed mask in its orbit. The
    # permutation sends representative positions to the mask in use.
    index = {}
    reps = []
    for m in range(1 << 15):
        if m in index:
            continue
        reps.append(m)
        read = [j for j in range(15) if m >> j & 1]
        for perm in maps:
            mask = sum(perm[j] for j in read)
            if mask not in index:
                rank = {perm[j]: 1 << k for k, j in enumerate(read)}
                index[mask] = m, rank, perm
    return index, reps


def permuted_values(images):
    values = [0]
    for image in images:
        values += [x | image for x in values]
    return values


def solve(records):
    # Within this function bit zero denotes position 01. The hidden bit is
    # entirely absent. Each visible record denotes two equally weighted tables.
    good = {x >> 1 for x in records}
    maps = list(symmetries())
    for perm in maps:
        moved = permuted_values(perm)
        if any(moved[x] not in good for x in good):
            raise ValueError("relabeling changed visible membership")
    index, reps = indexing(maps)
    full = (1 << 15)-1
    # -1 means every continuation fits, 0 means none, positive means the
    # minimum TOTAL replies for these visible completions. Terminals cost zero.
    cost = {full: [-int(x in good) for x in range(full+1)]}
    choices = {}
    for m in reversed(reps[:-1]):
        known = [1 << i for i in range(15) if m >> i & 1]
        size = 1 << len(known)
        price = (full+1)//size
        best = [1 << 30]*size
        action = bytearray(size)
        for i in range(15):
            b = 1 << i
            if b & m:
                continue
            rep, rank, _ = index[m | b]
            child = cost[rep]
            yes = rank[b]
            for k, no in enumerate(permuted_values(rank[z] for z in known)):
                left, right = child[no], child[no | yes]
                if left == right and left <= 0:
                    q = left
                else:
                    q = price + max(0, left) + max(0, right)
                if q < best[k]:
                    best[k], action[k] = q, i
        cost[m] = best
        choices[m] = action

    def at(m, a):
        rep, rank, perm = index[m >> 1]
        k = sum(weight for pos, weight in rank.items() if pos & (a >> 1))
        value = cost[rep][k]
        bit = (perm[choices[rep][k]] << 1) if value > 0 else 0
        return value, bit

    print("symmetries", len(maps), "representatives", len(reps),
          "states evaluated", sum(map(len, cost.values())))
    return at
