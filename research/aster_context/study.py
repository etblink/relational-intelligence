"""Every placement, target and single bad cell, including unread flips."""
from collections import Counter, defaultdict
import csv
from itertools import combinations
from pathlib import Path
from infer import (ONE, PROFILES, alternatives, conclusion, history_state,
                   read, select_cells)

OUT = Path(__file__).with_name("results")
MODES = ("full", "fixed", "guided")
LAYOUTS = tuple("".join("B" if i in indices else "A" for i in range(6))
                for indices in combinations(range(6), 3))


def flip(s, i):
    return s[:i] + str(1-int(s[i])) + s[i+1:]


def observed(history, target, error):
    # 0 means clean, 1..24 are the historical cells, 25..27 the three target cues.
    data = list(history)
    if 1 <= error <= 24:
        row, pos = divmod(error-1, 4)
        data[row] = flip(data[row], pos)
    elif error:
        target = flip(target, error-24)
    return tuple(data), target


def save(rows, name):
    with (OUT / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def census():
    results, counts = [], defaultdict(Counter)
    for i, a in enumerate(PROFILES):
        for b in PROFILES[i:]:
            distance = sum(x != y for x, y in zip(a[1:], b[1:]))
            kind = "constant" if a == b else "equal" if a[0] == b[0] else "opposite"
            modes = MODES if kind == "opposite" and distance == 3 else ("full",)
            for placement in (("AAAAAA",) if a == b else LAYOUTS):
                history = tuple(a if x == "A" else b for x in placement)
                for true in ((a,) if a == b else (a, b)):
                    row = dict(A=a, B=b, layout=placement, target=true, full="", fixed="", guided="")
                    for error in range(28):
                        raw, target = observed(history, "?" + true[1:], error)
                        for mode in modes:
                            schedule = select_cells("".join(r[0] for r in raw), mode)
                            visible = read(raw, schedule)
                            state = history_state(visible)
                            possibilities = alternatives(state, target)
                            assert possibilities[int(true[0])], (a, b, placement, true, error, mode)
                            forced = not (state[1] & ONE)
                            if kind == "constant":
                                assert not forced
                            code = {"support": "S", "gap": "G", "open": "U"}[conclusion(possibilities)]
                            row[mode] += code if forced else code.lower()
                            c = counts[kind, distance, mode]
                            c["total"] += 1
                            c["historical_split_forced"] += forced
                            c[code] += 1
                            c["unique_history"] += state[1].bit_count() == 1
                    results.append(row)
    summary = [dict(Q=kind, distance=d, mode=m, **{key: c[key] for key in
                    ("total", "historical_split_forced", "unique_history", "S", "G", "U")})
               for (kind, d, m), c in sorted(counts.items())]
    return results, summary


def collisions():
    examples = []
    for d in range(3):
        other = "1" + "1" * d + "0" * (3-d)
        visible = "?100" if d else "?000"
        history = ("0000",)*3 + (other,)*3
        masks = alternatives(history_state(history), visible)
        assert all(masks)
        examples.append(dict(distance=d, A=history[0], B=other, target=visible,
                             true_if_support="0000", true_if_gap=other))
    return examples


def main():
    OUT.mkdir(exist_ok=True)
    rows, summary = census()
    save(rows, "cases.csv")
    save(summary, "totals.csv")
    save(collisions(), "collisions.csv")
    print("Q, distance, method, total, one excluded, unique history, support, gap, open")
    for row in summary:
        print(*row.values())


if __name__ == "__main__":
    main()
