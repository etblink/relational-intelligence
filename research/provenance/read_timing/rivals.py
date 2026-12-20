"""Post hoc check. Marginalize unused rows and enumerate address policies."""
from collections import Counter, defaultdict
from itertools import product
import json

bits = (0, 1)
pairs = tuple(product(bits, repeat=2))


def rule_output(r, b, c, d):
    return (c, d)[b ^ r]


def audit(shared):
    scores = defaultdict(Counter)
    misuse = Counter()
    denominator = Counter()
    for target, cancel, address in product(bits, (-1, 0, 1), range(4)):
        source, slot = divmod(address, 2)
        active = source != target or slot != cancel
        for pair in pairs:
            if shared and pair[0] != pair[1]:
                continue
            for b, c, d, fresh in product(bits, repeat=4):
                if address == 0:
                    denominator[target, cancel] += 1
                if not active:
                    continue
                observed = rule_output(pair[source], b, c, d)
                compatible = {r for r in bits if rule_output(r, b, c, d) == observed}
                if len(compatible) != 1:
                    continue
                if shared or source == target:
                    scores[target, cancel][address] += 1
                if not shared and address == 2*(1-target):
                    # Illegitimately transfer an identified source rule.
                    read = 1 - (fresh ^ next(iter(compatible)))
                    disclosed = all(len({rule_output(pair[target], fresh, *v)
                                          for v in pairs if v[read] == reply}) == 1
                                    for reply in bits)
                    misuse["unsupported"] += 1
                    misuse["exposed"] += int(disclosed)
                    assert disclosed == (pair[0] != pair[1])
    result = {}
    for label, notices in [("all", (-1, 0, 1)), ("intact", (-1,)), ("withdrawal", (0, 1))]:
        states = list(product(bits, notices))
        total = sum(denominator[s] for s in states)
        result[label] = out = {"cases_per_policy": total}
        for stage, classes in [("early", [0]*len(states)),
                               ("target", [t for t, _ in states]),
                               ("late", list(range(len(states))))]:
            values = Counter(sum(scores[s][policy[k]] for s, k in zip(states, classes))
                             for policy in product(range(4), repeat=1+max(classes)))
            out[stage] = {"policies": sum(values.values()), "best": max(values),
                          "ties": values[max(values)]}
        out["opposite"] = [sum(scores[t, n][2*(1-t)+i] for t, n in states) for i in bits]
    if not shared:
        result["false_sharing"] = dict(misuse, cases=sum(denominator.values()))
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps({"independent": audit(False), "shared": audit(True)}, indent=2))

