"""Exact overlap, then replay one additional note with the old observation tree."""
from collections import Counter

from meaning import (ALL, INDIVIDUAL, PACKETS, TARGETS, WORLDS, constant, describe,
                     leaves, outcomes, policies, select, statuses)
from study import OUT, save


def arrivals(packet):
    for i, mark in enumerate(packet):
        if mark == ".":
            for sign in "+-":
                yield packet[:i] + sign + packet[i+1:]


def settled(bits, plan):
    return [sum(pool for _, pool in leaves(plan) if constant(a, pool) and constant(b, pool))
            for a, b in bits]


def example(before, after, t, w, plans, bits, direction):
    result = dict(before=before, after=after, direction=direction,
                  stage=TARGETS[t][0], proposal=TARGETS[t][1],
                  world="".join(map(str, WORLDS[w])))
    for tag in ("decision", "individual"):
        plan = plans[tag]
        reply, pool = next((r, g) for r, g in leaves(plan) if (g >> w) & 1)
        result[tag] = describe(plan)
        result[tag + "_reply"] = reply
        result[tag + "_set"] = statuses(bits[t], pool)
    return result


def compare(before, after, plans, bits, witnesses):
    totals = Counter(both=0, gain=0, loss=0, neither=0)
    kind = "current" if before == after else "arrival"
    d, i = (settled(bits, plans[k]) for k in ("decision", "individual"))
    for t, (a, b) in enumerate(zip(d, i)):
        groups = dict(both=a & b, gain=a & ~b, loss=b & ~a, neither=ALL ^ (a | b))
        for tag, mask in groups.items():
            totals[tag] += mask.bit_count()
            if mask and tag in ("gain", "loss") and (kind, tag) not in witnesses:
                w = (mask & -mask).bit_length()-1
                witnesses[kind, tag] = example(before, after, t, w, plans, bits, tag)
    assert sum(totals.values()) == len(TARGETS) * len(WORLDS)
    return dict(before=before, after=after, **totals)


def main():
    OUT.mkdir(exist_ok=True)
    scores = {p: policies(outcomes(p)) for p in PACKETS}
    rows, best, witnesses = [], [], {}
    plans = {p: select(scores[p]) for p in PACKETS}
    for packet in PACKETS:
        incoming = list(arrivals(packet))
        for new in [packet, *incoming]:
            rows.append(compare(packet, new, plans[packet], outcomes(new), witnesses))
        if not incoming:
            continue
        totals = scores[packet]
        result = dict(packet=packet, arrivals=len(incoming))
        for method in ("individual", "decision"):
            def future(t):
                return sum(scores[new][t][0] for new in incoming)
            selected = plans[packet][method]
            top = totals[selected][0]
            options = [t for t, v in totals.items() if len(t) == 3 and v[0] == top
                       and (method == "decision" or all(q in INDIVIDUAL for q in t))]
            choice = max(options, key=lambda t: (future(t), totals[t][1]))
            result.update({method: future(selected), method + "_best": future(choice),
                           method + "_tree": describe(choice)})
        best.append(result)
    save("overlap.csv", rows)
    save("reuse.csv", best)
    if witnesses:
        save("witnesses.csv", list(witnesses.values()))
    assert len(rows) == 81 + 216 and len(best) == 65
    lines = ["Gain means decision-first only. Loss means individual only."]
    for same in (True, False):
        sums = Counter()
        for row in rows:
            if (row["before"] == row["after"]) == same:
                for key in ("both", "gain", "loss", "neither"):
                    sums[key] += row[key]
        lines.append(("Original " if same else "One arrival ") + str(dict(sums)))
    for tag in ("individual", "decision"):
        lines.append(f"{tag} retained {sum(r[tag] for r in best)}, "
                     f"best at original decision optimum {sum(r[tag+'_best'] for r in best)}")
    result = "\n".join(lines) + "\n"
    (OUT / "transfer.txt").write_text(result)
    print(result, end="")


if __name__ == "__main__":
    main()
