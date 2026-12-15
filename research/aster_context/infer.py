"""Learn compatible context profiles from visible cells. No generator labels."""
from functools import lru_cache
from itertools import combinations_with_replacement
import argparse

COLUMNS = "QXYZ"
PROFILES = tuple(f"{i:04b}" for i in range(16))
PAIRS = tuple(combinations_with_replacement(PROFILES, 2))
ALL = (1 << len(PAIRS)) - 1
ONE = sum(1 << i for i, (a, b) in enumerate(PAIRS) if a == b)


@lru_cache(None)
def fits(row, answer=None):
    """Bit sets of profile pairs explaining a row at cost zero and at most one."""
    if len(row) != 4 or set(row) - set("01?"):
        raise ValueError("each QXYZ row must contain four characters from 01?")
    costs = {p: sum(x != "?" and x != y for x, y in zip(row, p))
             if answer is None or p[0] == answer else 2 for p in PROFILES}
    exact = near = 0
    for i, (a, b) in enumerate(PAIRS):
        cost = min(costs[a], costs[b])
        if cost == 0:
            exact |= 1 << i
        if cost <= 1:
            near |= 1 << i
    return exact, near


def extend(state, row, answer=None):
    exact, near = state
    zero, one = fits(row, answer)
    return exact & zero, (near & zero) | (exact & one)


def history_state(history):
    state = ALL, ALL
    for row in history:
        state = extend(state, row)
    return state


def refutation(history):
    """Find two disjoint pairs of cells with opposite bits in the same column."""
    pairs = []
    for column, values in zip(COLUMNS, zip(*history, strict=True)):
        zeros = [i for i, x in enumerate(values, 1) if x == "0"]
        ones = [i for i, x in enumerate(values, 1) if x == "1"]
        pairs.extend((column, a, b) for a, b in zip(zeros, ones))
        if len(pairs) >= 2:
            return pairs[:2]
    return []


def alternatives(state, target):
    if len(target) != 4 or target[0] != "?":
        raise ValueError("Q must be withheld from the target")
    return tuple(extend(state, target, q)[1] for q in "01")


def select_cells(qs, mode):
    """Freeze a schedule from old Q values alone, before seeing the target."""
    if len(qs) != 6 or set(qs) - set("01"):
        raise ValueError("the acquisition design needs six recorded Q values")
    if mode == "full":
        return ("XYZ",) * 6
    if mode == "fixed":
        return ("YZ", "YZ", "XZ", "XZ", "XY", "XY")
    if mode != "guided":
        raise ValueError(mode)
    groups = [[i for i, x in enumerate(qs) if x == q] for q in "01"]
    small, large = sorted(groups, key=len)
    if len(small) not in (2, 3):
        raise ValueError("Q split outside the guided design")
    schedule = [""] * 6
    for group, choices in ((small, "XYZ"), (large, "XYZ" if len(large) == 3 else "XXYY")):
        for i, cue in zip(group, choices):
            schedule[i] = cue
    return tuple(schedule)


def read(history, schedule):
    return tuple("".join(x if c == "Q" or c in cells else "?"
                         for c, x in zip(COLUMNS, row))
                 for row, cells in zip(history, schedule, strict=True))


def conclusion(masks):
    return {(True, False): "support", (False, True): "gap",
            (True, True): "open", (False, False): "inconsistent"}[tuple(map(bool, masks))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", nargs="+", default=["0000"] * 3 + ["1111"] * 3)
    parser.add_argument("--target", default="?000", help="QXYZ, with Q withheld")
    parser.add_argument("--mode", choices=("as-is", "fixed", "guided"), default="guided")
    opt = parser.parse_args()
    try:
        history = tuple(opt.history)
        if any(len(row) != 4 or set(row) - set("01?") for row in history):
            raise ValueError("expected four QXYZ cells per historical record")
        if opt.mode != "as-is":
            schedule = select_cells("".join(r[0] for r in history), opt.mode)
            history = read(history, schedule)
        state = history_state(history)
        masks = alternatives(state, opt.target)
    except (IndexError, ValueError) as e:
        parser.error(str(e))
    print("Visible QXYZ rows", *history, "  Target", opt.target)
    print("Historical fits using one profile", (state[1] & ONE).bit_count())
    for column, zero, one in refutation(history):
        print(f"  {column} is 0 in archive {zero} and 1 in archive {one}.")
    print("Historical fits using at most two", state[1].bit_count())
    for bit, candidates in enumerate(masks):
        if candidates:
            idx = (candidates & -candidates).bit_length() - 1
            print(f"Q={bit} has {candidates.bit_count()} fits, e.g.", *PAIRS[idx])
    print("Fold under the two-profile cap:", conclusion(masks))


if __name__ == "__main__":
    main()
