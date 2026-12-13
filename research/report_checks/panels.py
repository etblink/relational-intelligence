"""Historical decisions and candidate interpretations of a recorded panel."""
import csv
from itertools import product
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[1] / "decision_inquiry" / "archive.csv"
VISIBLE = 65534
CONVENTION = (0,) + tuple((15 << (4*i)) & VISIBLE for i in range(4))
COPY = (0,) + tuple(1 << j for j in range(1, 16))


def history(full=False):
    tables = set()
    with ARCHIVE.open() as f:
        for record in csv.DictReader(f):
            h, w, decisions = (int(record[k]) for k in ("rows", "columns", "pass_bits"))
            for rr in product(range(h), repeat=4):
                for cc in product(range(w), repeat=4):
                    tables.add(sum(((decisions >> (i*w+j)) & 1) << k
                                   for k, (i, j) in enumerate(product(rr, cc))))
    return tables if full else {x & VISIBLE for x in tables}


def code(x):
    return f"m{x:04x}"


def name(j):
    return "-" if not j else f"{j//4}{j%4}"


def write(path, header, data):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header.split())
        w.writerows(data)


def check(ok, message):
    if not ok:
        raise ValueError(message)


def panels():
    # One bit per possible copy location, including no error in bit 0.
    visible = history()
    row = [sum(1 << j for j, flip in enumerate(COPY) if y ^ flip in visible)
           for y in range(0, 65536, 2)]
    for y in range(0, 65536, 2):
        yield y, tuple(row[(y ^ flip) >> 1] for flip in CONVENTION)


def opposites(rows):
    # A set bit marks an interpretation that reverses the raw decision.
    return tuple(r ^ 65535 for r in rows) if rows[0] & 1 else rows


def covers(diff):
    # For every choice of calibration checks, all copy positions incident
    # to an unchecked row are mandatory. Row and column zero cannot be asked.
    for selected in range(0, 32, 2):
        needed = diff[0]
        for i in range(1, 5):
            if not selected & (1 << i):
                needed |= diff[i]
        if not needed & 1:
            yield (selected.bit_count()+needed.bit_count(), selected, needed)
