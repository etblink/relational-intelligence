"""The finite world and two separate, injective renderings."""

from collections import defaultdict
from itertools import combinations, product
from random import Random

REPORTS = 5
PAIRS = tuple(combinations(range(REPORTS), 2))


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def partitions(prefix="0"):
    if len(prefix) == REPORTS:
        yield prefix
    else:
        for label in range(int(max(prefix)) + 2):
            yield from partitions(prefix + str(label))


def panels():
    return tuple(product(partitions(), repeat=2))


def matches(column):
    return tuple(column[first] == column[second] for first, second in PAIRS)


def facts(panel):
    return sum(int(value) << index
               for index, value in enumerate(matches(panel[0]) + matches(panel[1])))


def label_view(world):
    """Local numbers name randomly ordered rows of token records."""
    random = Random(1117)
    records = []
    for index, panel in enumerate(world):
        author_names = random.sample(range(1000), REPORTS)
        source_names = random.sample(range(1000), REPORTS)
        record = tuple(zip((f"A{author_names[int(x)]}" for x in panel[0]),
                           (f"S{source_names[int(x)]}" for x in panel[1])))
        records.append((index, record))
    random.shuffle(records)
    require(len({record for _, record in records}) == len(world), "label view collision")
    return {index: local for local, (index, _) in enumerate(records)}


def match_view(world):
    """Use a separate order and serialize the signed comparison tables."""
    random = Random(9539)
    positions = list(range(2 * len(PAIRS)))
    random.shuffle(positions)
    records = []
    for index, panel in enumerate(world):
        bits = matches(panel[0]) + matches(panel[1])
        record = "".join("+" if bits[i] else "-" for i in positions)
        records.append((index, record))
    random.shuffle(records)
    require(len({record for _, record in records}) == len(world), "match view collision")
    return {index: local for local, (index, _) in enumerate(records)}


def toggle(column, positions):
    changed = [int(bit) ^ int(i in positions) for i, bit in enumerate(column)]
    return "".join(str(bit ^ changed[0]) for bit in changed)


def positive_pairs(world):
    """Same vertices under each pairing, with a different partner in each."""
    lookup = {panel: i for i, panel in enumerate(world)}
    columns = tuple(partitions())
    weak = tuple(column for column in columns if int(max(column)) < 2)
    strong = tuple(column for column in columns if int(max(column)) >= 2)
    mixtures = {"first": [], "second": [], "both": []}
    for axis in (0, 1):
        fixed_columns = strong if axis == 0 else strong + weak[:10]
        for rank, fixed in enumerate(fixed_columns):
            first = rank % REPORTS
            second = (rank + 1) % REPORTS
            for column in weak:
                panel = (column, fixed) if axis == 0 else (fixed, column)
                start = lookup[panel]
                for name, positions in (("first", (first,)), ("second", (second,)),
                                        ("both", (first, second))):
                    alternative = list(panel)
                    alternative[axis] = toggle(column, positions)
                    end = lookup[tuple(alternative)]
                    if start < end:
                        mixtures[name].append((start, end))
    endpoints = []
    for name, pairs in mixtures.items():
        touched = {vertex for pair in pairs for vertex in pair}
        require(len(pairs) == 656 and len(touched) == 1312, name)
        endpoints.append(touched)
    require(all(ids == endpoints[0] for ids in endpoints), "different endpoint set")
    return mixtures


def groups(messages):
    result = defaultdict(list)
    for vertex, message in enumerate(messages):
        result[message].append(vertex)
    return dict(result)
