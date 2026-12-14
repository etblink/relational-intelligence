"""Evaluate retained evidence and choose one old comparison if it will suffice."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations
from panels import PAIRS, REPORTS, facts

REPORT_IDS = tuple(range(REPORTS))
PAIR_INDEX = {pair: index for index, pair in enumerate(PAIRS)}


def pair_fact(axis, first, second):
    pair = tuple(sorted((first, second)))
    return 1 << (axis * len(PAIRS) + PAIR_INDEX[pair])


def triangle(keep, axis):
    return sum(pair_fact(axis, a, b) for a, b in combinations(keep, 2))


@dataclass(frozen=True)
class Arrival:
    survivors: tuple
    axis: int
    anchor: int | None

    @property
    def name(self):
        return "fresh" if self.anchor is None else "linked"

    @property
    def retired(self):
        return tuple(i for i in REPORT_IDS if i not in self.survivors)

    def needed(self):
        a, b = self.survivors
        if self.anchor is None:
            return pair_fact(self.axis, a, b)
        return (pair_fact(0, a, b) | pair_fact(1, a, b)
                | pair_fact(self.axis, a, self.anchor) | pair_fact(self.axis, b, self.anchor))

    def archive(self, available):
        if available == "all":
            return tuple(1 << i for i in range(2 * len(PAIRS)))
        if available == "retired":
            return tuple(pair_fact(axis, a, b)
                         for axis in (0, 1) for a, b in combinations(self.retired, 2))
        raise ValueError(available)


def arrivals():
    for pair in PAIRS:
        for axis in (0, 1):
            yield Arrival(pair, axis, None)
            for report in REPORT_IDS:
                if report not in pair:
                    yield Arrival(pair, axis, report)


def withdrawals(word):
    outcomes = []
    for size in (4, 3):
        for keep in combinations(REPORT_IDS, size):
            triples = list(combinations(keep, 3))
            for reviewer in (0, 1, 2):
                outcomes.append(any(
                    (triangle(t, 0 if reviewer == 2 else reviewer)
                     | (triangle(t, 1) if reviewer == 2 else 0)) & word == 0
                    for t in triples))
    return tuple(outcomes)


def codes_for(keys):
    index = {}
    return tuple(index.setdefault(key, len(index)) for key in keys)


def compact_withdrawal(world):
    return codes_for(tuple(None if int(max(column)) < 2 else column for column in panel)
                     for panel in world)


def compact_archive(world, rows):
    # The paired 11-bit construction from the earlier arrival study.
    merged = {}
    for row in rows:
        a = row["author1"], row["source1"]
        b = row["author2"], row["source2"]
        if a == b or a in merged or b in merged:
            raise ValueError("invalid archived merger")
        merged[a] = merged[b] = min(a, b)
    return codes_for(merged.get(panel, panel) for panel in world)


def truth(word, needed):
    return not (word & needed)


def possible(words, needed):
    return frozenset(truth(word, needed) for word in words)


def split_guarantees(words, needed, fact):
    # Nonconstant binary outcome is settled after a comparison precisely
    # when outcome and comparison split the candidates in the same way.
    zero_answers = set()
    one_answers = set()
    for word in words:
        reply = one_answers if word & fact else zero_answers
        reply.add(truth(word, needed))
        if len(reply) > 1:
            return False
    return bool(zero_answers) and bool(one_answers)


def choose(words, needed, archive):
    """Pick using the candidate class. The actual old panel is unavailable."""
    return next((fact for fact in archive if split_guarantees(words, needed, fact)), None)


def indistinguishable(words, needed, archive):
    mask = sum(archive)
    by_reply = defaultdict(set)
    for word in words:
        by_reply[word & mask].add(truth(word, needed))
    return any(len(answers) > 1 for answers in by_reply.values())


def filter_reply(words, fact, reply):
    return tuple(word for word in words if bool(word & fact) == reply)


def observe(panel, fact):
    index = fact.bit_length() - 1
    axis, pair = divmod(index, len(PAIRS))
    a, b = PAIRS[pair]
    return panel[axis][a] == panel[axis][b]
