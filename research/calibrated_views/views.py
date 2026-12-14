"""Exact local observations and admissible report and axis correspondences."""

from collections import defaultdict
from itertools import permutations

from panels import PAIRS, facts, panels, require

REPORTS = tuple(range(5))
STAR = tuple((0, report) for report in REPORTS[1:])
LEFT_EDGES = STAR + ((1, 2),)
RIGHT_EDGES = STAR + ((1, 2), (3, 4))
EDGE_INDEX = {edge: index for index, edge in enumerate(PAIRS)}
MAPS = tuple(((0,) + ordering, swap)
             for ordering in permutations(REPORTS[1:]) for swap in (0, 1))
SHARED_MASK = (1 << 8) - 1

BALANCED = "00011", "00101"
CONTRAST = "01111", "00000"
ANCHORS = (BALANCED, CONTRAST)
TRIALS = {
    "overlap": ((0, 2, 1, 4, 3), 1),
    "complementary": ((0, 3, 1, 4, 2), 1),
}


def local_slots(edges, mapping=MAPS[0]):
    # Keep the same eight spoke slots in both views. Put chords afterward.
    ordering, swap = mapping
    incident = [(axis, pair) for axis in (0, 1) for pair in edges[:4]]
    chords = [(axis, pair) for axis in (0, 1) for pair in edges[4:]]
    slots = []
    for local_axis, (first, second) in incident + chords:
        edge = tuple(sorted((ordering[first], ordering[second])))
        slots.append(1 << ((local_axis ^ swap) * len(PAIRS) + EDGE_INDEX[edge]))
    return slots


def project(world_bits, slots):
    return sum(int(bool(world_bits & mask)) << index for index, mask in enumerate(slots))


def invert(codes):
    sets = defaultdict(int)
    for index, code in enumerate(codes):
        sets[code] |= 1 << index
    return dict(sets)


def members(bits):
    while bits:
        member = bits & -bits
        yield member.bit_length() - 1
        bits ^= member


def coverage(mapping):
    order, _ = mapping
    return "overlap" if any(tuple(sorted((order[a], order[b]))) == (1, 2)
                            for a,b in RIGHT_EDGES[4:]) else "complementary"


class Population:
    """An exhaustively enumerated hypothesis family, broader than any record."""

    def __init__(self):
        self.worlds = panels()
        self.bits = tuple(map(facts, self.worlds))
        self.actual_indices = {world: i for i, world in enumerate(self.worlds)}
        self.left = tuple(project(w, local_slots(LEFT_EDGES)) for w in self.bits)
        self.right = tuple(tuple(project(w, slots) for w in self.bits)
                           for slots in (local_slots(RIGHT_EDGES, m) for m in MAPS))
        self.left_index = invert(self.left)
        self.right_index = tuple(map(invert, self.right))
        self.fact_worlds = tuple(sum(1 << i for i,w in enumerate(self.bits) if w & 1 << f)
                                 for f in range(2 * len(PAIRS)))
        # Map support depends only on observations, never a hidden identity
        # from any particular test world.
        self.full_support = defaultdict(int)
        self.star_support = defaultdict(int)
        for k, right in enumerate(self.right):
            flag = 1 << k
            for a,b in set(zip(self.left, right, strict=True)):
                self.full_support[a,b] |= flag
                self.star_support[a & SHARED_MASK, b & SHARED_MASK] |= flag

    def outputs_for(self, transform, world):
        index = self.actual_indices[world]
        return self.left[index], self.right[transform][index]

    def calibration(self, matched_records, shared_only=True):
        admissible = (1 << len(MAPS)) - 1
        for a,b in matched_records:
            if shared_only:
                admissible &= self.star_support[a & SHARED_MASK, b & SHARED_MASK]
            else:
                admissible &= self.full_support[a,b]
        return admissible

    def consistent(self, a, b, allowed):
        restricted = allowed & self.full_support[a,b]
        cells = {t: self.left_index[a] & self.right_index[t][b] for t in members(restricted)}
        require(all(cells.values()), "support / exact completions mismatch")
        return cells

    def right_only(self, b, allowed):
        result = 0
        for t in members(allowed):
            result |= self.right_index[t].get(b, 0)
        return result

    def actual_groups(self, transform):
        controls = {self.actual_indices[p] for p in ANCHORS}
        values = defaultdict(int)
        for i,(a,b) in enumerate(zip(self.left,self.right[transform],strict=True)):
            if i not in controls:
                values[a,b] |= 1 << i
        return values
