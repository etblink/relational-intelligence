"""Run the bounded inquiry study and write deterministic case tables."""
from collections import Counter, defaultdict
import csv
from pathlib import Path

from meaning import (ALL, ATOMIC, DIFF, PACKETS, SAME, TARGETS, classes, describe,
                     frontier, leaves, outcomes, policies, relations, select, statuses)

OUT = Path(__file__).with_name("results")


def save(filename, rows):
    with (OUT / filename).open("w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def narrow(columns, pool):
    sub = pool & ATOMIC
    counts = dict(correct=0, wrong=0, open=0, inconsistent=0)
    for bits in columns:
        if not sub:
            counts["inconsistent"] += pool.bit_count()
        elif len(statuses(bits, sub)) > 1:
            counts["open"] += pool.bit_count()
        else:
            group = next(part for part in classes(bits) if part & sub)
            counts["correct"] += (group & pool).bit_count()
            counts["wrong"] += (pool & ~group).bit_count()
    return counts


def run():
    OUT.mkdir(exist_ok=True)
    choices, efficient, trace, cells = [], [], [], []
    overview = defaultdict(Counter)
    restricted = Counter()
    for packet in PACKETS:
        bits = outcomes(packet)
        for (stage, name), (s, o) in zip(TARGETS, bits):
            cells.append(dict(packet=packet, stage=stage, proposal=name,
                              support=f"{s:0128x}", opposition=f"{o:0128x}"))
        totals = policies(bits)
        assert len(totals) == 1 + 13 + 13*12*12
        plans = select(totals)
        for (d, k), t in frontier(totals):
            efficient.append(dict(packet=packet, decisions=d, relations=k, questions=describe(t)))
        for tag, plan in plans.items():
            d, k = totals[plan]
            nd = ns = unresolved = seen = 0
            for reply, group in leaves(plan):
                assert group and not group & seen
                seen |= group
                size = group.bit_count()
                labels = relations(group)
                nd += labels.count("D") * size
                ns += labels.count("S") * size
                unresolved += labels.count("?") * size
                if tag in ("decision", "relation"):
                    leaf = dict(packet=packet, policy=tag, reply=reply,
                                fields=labels, remaining=size,
                                outcomes=" ".join(statuses(b, group) for b in bits))
                    counts = narrow(bits, group)
                    trace.append(dict(**leaf, **counts))
                    if tag == "decision":
                        restricted.update(counts)
            assert seen == ALL and nd + ns == k and k + unresolved == 1024
            choices.append(dict(packet=packet, policy=tag, questions=describe(plan),
                                decisions=d, distinct=nd, same=ns, unknown=unresolved))
            for scope in ("all", "complete" if "." not in packet else "incomplete"):
                overview[scope, tag].update(packets=1, decisions=d, distinct=nd, same=ns,
                                             unknown=unresolved, relations=k)
    summary = [dict(scope=s, policy=p, **count) for (s, p), count in overview.items()]
    save("truth.csv", cells)
    save("policies.csv", choices)
    save("frontier.csv", efficient)
    save("transcripts.csv", trace)
    save("totals.csv", summary)
    assert sum(restricted.values()) == 81 * 512 * 9
    lines = ["Aster mixed specimens", "81 packets, 512 readings, 9 decisions and 2 relations per reading",
             "policy          decisions     same distinct  unknown"]
    for row in summary:
        if row["scope"] == "all":
            lines.append("{policy:14} {decisions:10} {same:8} {distinct:8} {unknown:8}".format(**row))
    lines.append("Projection-only decoder on decision-first transcripts " + str(dict(restricted)))
    for k, m in enumerate(SAME):
        agree = ALL ^ DIFF[2*k]
        lines.append(f"Field {k+1} agreement on 10 in {agree.bit_count()} readings, "
                     f"of which {(agree & ~m).bit_count()} differ on 01.")
    for baseline in ("fixed", "individual", "relation"):
        d = [x["decisions"] for x in choices if x["policy"] == "decision"]
        b = [x["decisions"] for x in choices if x["policy"] == baseline]
        assert all(x >= y for x, y in zip(d, b))
        lines.append(f"Decision-first vs {baseline}: {sum(d)-sum(b)} additional decisions "
                     f"on {sum(x > y for x, y in zip(d, b))} packets.")
    text = "\n".join(lines) + "\n"
    (OUT / "summary.txt").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    run()
