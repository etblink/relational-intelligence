"""RI-WD-15. Python 3.12, standard library. No external inputs."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
import json

BITS = (0, 1)
INPUTS = tuple(product(BITS, repeat=3))
RULES = tuple(product(BITS, repeat=2))


def value(rule, b, c, d):
    return c if rule == b else d


@cache
def permissible(rule, b):
    # Enumerate both replies and both possibilities for the unobserved bit.
    safe = []
    for index, action in enumerate("CD"):
        if all({value(rule, b, c, d) for c, d in RULES
                if (c, d)[index] == reply} == {0, 1} for reply in BITS):
            safe.append(action)
    assert len(safe) == 1
    return safe[0]


@cache
def infer(rows, target, b, shared):
    possible = {pair[target] for pair in RULES
                if (not shared or pair[0] == pair[1])
                and all(value(pair[i // 2], x, y, z) == a
                        for i, x, y, z, a in rows)}
    assert possible
    safe = {permissible(r, b) for r in possible}
    decision = safe.pop() if len(safe) == 1 else "-"
    # Separate decoder. Only a discordant example identifies the active input.
    bits = {x if a == y else 1-x for i, x, y, z, a in rows
            if (shared or i // 2 == target) and y != z}
    assert len(bits) <= 1
    direct = "-" if not bits else ("D" if b in bits else "C")
    assert direct == decision
    return decision


def schedules(t, removed):
    slots = (2*t, 2*t+1)
    live = tuple(i for i in slots if i != removed)
    return {**{f"fixed{i}": (i,) for i in range(4)},
            "target0": slots[:1], "target1": slots[1:],
            "late": live[:1], "late_reverse": live[-1:],
            "none": (), "target_all": live,
            "all": tuple(i for i in range(4) if i != removed),
            "ignore_notice": slots[:1]}


@cache
def menus(t, removed):
    return schedules(t, removed)


def study(shared):
    stats = defaultdict(Counter)
    revision = Counter()
    for rules in RULES:
        if shared and rules[0] != rules[1]:
            continue
        for inputs in product(INPUTS, repeat=4):
            archive = tuple((i, *row, value(rules[i//2], *row))
                            for i, row in enumerate(inputs))
            for t, b, cancel in product(BITS, BITS, (None, 0, 1)):
                removed = None if cancel is None else 2*t + cancel
                picks = menus(t, removed)
                before = infer(archive, t, b, shared)
                actual = permissible(rules[t], b)
                decisions = {}
                for name, ids in picks.items():
                    live = tuple(archive[i] for i in ids if i != removed)
                    warranted = infer(live, t, b, shared)
                    choice = warranted
                    if name == "ignore_notice":
                        choice = infer((archive[ids[0]],), t, b, shared)
                    decisions[name] = (choice, warranted)
                full = decisions["all"][0]
                if cancel is not None:
                    revision["withdrawals"] += 1
                    if before != "-" and full == "-":
                        revision["lost_only_discriminator"] += 1
                    if all(y != z for _, x, y, z, a in archive[2*t:2*t+2]):
                        assert before == full == actual == decisions["late"][0]
                        revision["both_identify_preserved"] += 1

                group = "intact" if cancel is None else "withdrawal"
                for name, (choice, warranted) in decisions.items():
                    if warranted != "-":
                        assert warranted == full == actual
                    c = stats[group, name]
                    c["cases"] += 1
                    c["reads"] += len(picks[name])
                    c["supported"] += int(choice == warranted != "-")
                    c["unsupported"] += int(choice != warranted)
                    c["exposed"] += int(choice not in ("-", actual))
                    c["missed_by_stop"] += int(choice == "-" and full != "-")
    for group in ("intact", "withdrawal"):
        for family in (("fixed0", "fixed1", "fixed2", "fixed3"),
                       ("target0", "target1"), ("late", "late_reverse")):
            assert all(stats[group, n] == stats[group, family[0]] for n in family)
    return {"revision": revision, **{g: {n: v for (k, n), v in stats.items() if k == g}
                                   for g in ("intact", "withdrawal")}}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps({"independent": study(False), "shared": study(True)},
                     indent=2, sort_keys=True))
