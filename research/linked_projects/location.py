"""Separate a source pattern guarantee from conditional forecast robustness."""
from collections import Counter
from itertools import combinations
from images import check, core, images, table, write
from parents import classes
from reference import bits, location


def run():
    small = [core(table(b, 3, 3)) for b in (351, 95, 143)]
    targets = [core(table(x)) for x in (54, 55)]
    pair, forecast = bytearray(65536), bytearray(65536)
    for x in range(65536):
        rows = table(x)
        pair[x] = any(len(set(zip(u, v))) == 4 for u, v in combinations(rows, 2))
        known = images(core(rows))
        if sum(k in known for k in small) >= 2:
            forecast[x] = sum(1 << i for i, k in enumerate(targets) if k in known)
    check(sum(v & 1 for v in forecast) == 288 and sum(v >> 1 for v in forecast) == 7056,
          "agreement with labelled cuts")
    single = [0]+[1 << i for i in range(1, 16)]
    masks = [single, single.copy(), single.copy()]
    for i, j in combinations(range(1, 16), 2):
        masks[1 if i//4 == j//4 else 2].append((1 << i) | (1 << j))
    # Complete hidden bit, convention and changed bits independently.
    changes = [{f ^ r ^ h for f in group for r in (0, 14, 240, 3840, 61440) for h in (0, 1)}
               for group in masks]
    tally, examples = Counter(), {}
    for _, plain, reverse in classes():
        for y in sorted(plain | reverse):
            for k, edits in enumerate(changes):
                guaranteed, answers, lost = True, 0, False
                for edit in sorted(edits):
                    x = y ^ edit
                    guaranteed &= bool(pair[x])
                    answers |= forecast[x]
                    if not pair[x] and forecast[x] == 2:
                        lost = True
                        examples.setdefault("without_pair", (y, x))
                tally[k, guaranteed, answers, lost] += 1
                check(guaranteed == (k != 2), ("pair", y, k))
                check(answers == (3 if k == 1 and (y & 14) in (0, 14) else 2), ("answer", y, k))
    write("location.csv", "source_errors guaranteed_pair answers possible_A_without_pair panels",
          ((("single", "same", "different")[k], g, ("none", "S", "A", "both")[v], lost, n)
           for (k, g, v, lost), n in sorted(tally.items())))
    print("copy masks, distinct source tables per report", [(len(m), len(e)) for m, e in zip(masks, changes)])
    check(forecast[0xf560] == 3 and pair[0xf560] and 0xc000 in changes[1], "same-row example")
    examples["both_answers"] = (0x3560, 0xf560)
    for kind, (y, x) in examples.items():
        print(kind, f"m{y:04x}", f"m{x:04x}", table(x))
        for b in (351, 95, 143):
            if core(table(b, 3, 3)) in images(core(table(x))):
                print(b, location(bits(x, 4, 4), 3, b))
        for v in (54, 55):
            if core(table(v)) in images(core(table(x))):
                print(v, location(bits(x, 4, 4), 4, v))
