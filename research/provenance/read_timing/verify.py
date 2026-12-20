"""Full-history verification. No imports from the other studies."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path

BITS = (0, 1)
ROWS = tuple(product(BITS, repeat=3))


def histories(n):
    for first, second in product(BITS, repeat=2):
        for inputs in product(ROWS, repeat=n+2):
            seen = {}
            for i, (b, c, d) in enumerate(inputs):
                selector = first if i < n else second
                a = (c, d)[int(b != selector)]
                seen[str(i)] = (b, c, d, a)
            seen["link"] = first != second
            yield first, seen


def schedule(n, k, replies):
    # Consult up to k-1 outside records, saving the last access for
    # the relation if helpful, or a local example otherwise.
    if len(replies) >= k:
        return None
    for i in range(n, n+2):
        if str(i) in replies:
            _, c, d, _ = replies[str(i)]
            if c != d:
                return "link" if "link" not in replies else None
        elif len(replies) < k-1:
            return str(i)
    for i in range(n):
        if str(i) not in replies:
            return str(i)
    return None


def transcript(n, k, seen):
    answers = {}
    while (query := schedule(n, k, answers)) is not None:
        assert query not in answers
        answers[query] = seen[query]
    assert len(answers) <= k
    return tuple(answers.items())


def safe_count(groups):
    # A fresh reading must be safe for every rule consistent with this view.
    # The safe choice is D iff fresh B equals the target rule.
    return sum(sum(counts) for counts in groups.values() if 0 in counts)


def verify(n, expected):
    addresses = tuple(map(str, range(n+2))) + ("link",)
    tables = {p: defaultdict(lambda: [0, 0]) for p in combinations(addresses, 2)}
    dynamic = [defaultdict(lambda: [0, 0]) for _ in range(6)]
    size = 0
    for r, seen in histories(n):
        size += 1
        for (a, b), table in tables.items():
            table[seen[a], seen[b]][r] += 1
        for k, groups in enumerate(dynamic):
            groups[transcript(n, k, seen)][r] += 1
    fixed = {"+".join(p): safe_count(table) for p, table in tables.items()}
    # For each first answer, choose the best second address separately.
    early = {}
    for a in addresses:
        by_answer = defaultdict(dict)
        for pair, table in tables.items():
            if a not in pair:
                continue
            for key, counts in table.items():
                cell = by_answer[key[pair.index(a)]]
                cell[pair] = cell.get(pair, 0) + (sum(counts) if 0 in counts else 0)
        early[a] = sum(max(cell.values()) for cell in by_answer.values())
    counts = [safe_count(d) for d in dynamic]
    assert max(early.values()) == counts[2]
    assert Fraction(max(fixed.values()), size) == Fraction(expected["2"]["fixed_with_link_option"])
    for k, count in enumerate(counts):
        assert Fraction(count, size) == Fraction(expected[str(k)]["link_available"])
    return dict(histories=size, fixed_pairs=fixed, best_second_by_first_address=early,
                constructed_policy_by_budget=counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    expected = json.loads(Path(__file__).with_name("transfer.json").read_text())
    print(json.dumps({n: verify(n, expected[f"live_target_{n}"]["optima"])
                      for n in (1, 2)}, indent=2, sort_keys=True))
