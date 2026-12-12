"""Post-run check of the lower bound. No imports from either study program."""
from functools import lru_cache
from itertools import product

# Expand all scenarios before searching. Every possible question is now a
# deterministic split of a set of scenarios. No graph or symmetry reductions.
answer = [0] * 16
classes = [0] * 4
size = 0
for axis in product((0, 1), repeat=7):
    row, col = axis[:4], (axis[0], *axis[4:])
    table = [(row[j] + col[i] + row[0]) % 2 for i in range(4) for j in range(4)]
    for bad in range(16):  # zero stands for no corrupted reply
        scenario = 1 << size
        size += 1
        classes[2*table[5] + table[0]] |= scenario
        for q in range(1, 16):
            if table[q] != (bad == q):
                answer[q] |= scenario


@lru_cache(maxsize=50000)
def wins(live, left):
    # All surviving scenarios need the same pair to stop.
    if any(live & group == live for group in classes):
        return True
    if left == 0:
        return False
    for q in range(1, 16):
        yes = live & answer[q]
        if yes and yes != live:  # previous questions automatically have constant replies
            if wins(yes, left - 1) and wins(live ^ yes, left - 1):
                return True
    return False


if __name__ == "__main__":
    universe = (1 << size) - 1
    print("scenarios", size, "classes", [c.bit_count() for c in classes])
    for depth in (8, 9):
        results = [wins(group, depth - 1) for group in (universe ^ answer[5], answer[5])]
        print("budget", depth, "wins after 11S and 11A", results)
        if size != 2048 or results != [depth == 9] * 2:
            raise ValueError("reassess minimax result")
