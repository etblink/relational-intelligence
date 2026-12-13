"""Keep the possible common sources of each pattern, independent of labels."""
import csv
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[1] / "decision_inquiry" / "archive.csv"
SOURCE = 0x3560
TEMPLATE = ("AASS", "ASAS")
ALL = (1 << 160) - 1
EVEN = ALL // 3


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def write(path, header, rows):
    with open(path, "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header.split())
        out.writerows(rows)


def table(value, h=4, w=4):
    return tuple("".join("SA"[(value >> (i*w+j)) & 1] for j in range(w)) for i in range(h))


def core(rows):
    return canonical(tuple(sorted(set(rows))))


@lru_cache(None)
def canonical(rows):
    # Repeated profiles add no expressive power. Try all orders of distinct
    # columns, sorting the rows to forget their original identities.
    columns = sorted(set(zip(*rows)))
    return min(tuple(sorted(map("".join, zip(*order)))) for order in permutations(columns))


def subsets(items):
    for mask in range(1, 1 << len(items)):
        yield tuple(v for i, v in enumerate(items) if (mask >> i) & 1)


@lru_cache(None)
def images(rows):
    result = set()
    for rr in subsets(rows):
        for cc in subsets(tuple(range(len(rows[0])))):
            result.add(core(tuple("".join(r[j] for j in cc) for r in rr)))
    return result


def sources():
    for convention in range(5):
        reversal = (15 << (4*(convention-1))) & 65534 if convention else 0
        for copy in range(16):
            visible = SOURCE ^ reversal ^ ((1 << copy) & 65534)
            for hidden in (0, 1):
                yield visible | hidden


def catalog():
    historical = set()
    with ARCHIVE.open() as f:
        for r in csv.DictReader(f):
            rows = table(int(r["pass_bits"]), int(r["rows"]), int(r["columns"]))
            historical.update(images(core(rows)))
    support = Counter()
    for i, source in enumerate(sources()):
        for k in images(core(table(source))):
            support[k] |= 1 << i
    return historical, images(core(TEMPLATE)), support


def groups():
    small = Counter(core(table(b, 3, 3)) for b in range(512))
    large = Counter(core(table(y)) for y in range(65536))
    return small, large


def run():
    past, template, source = catalog()
    small, large = groups()
    check(len(set(sources())) == 160, "source alternatives")
    check(set(small) <= set(large), "embedding")
    check(set(source) | past <= set(large), "missing core")
    write("images.csv", "core size3 size4 past template sources_hex",
          (("/".join(k), small[k], large[k], int(k in past), int(k in template),
            f"{source[k]:040x}") for k in sorted(large)))
    print("distinct cores", len(small), len(large))
    for key, allowed in (("archive", past), ("archive and template", past | template),
                         ("guaranteed", past | {k for k in source if source[k] == ALL}),
                         ("possible", past | set(source))):
        print(key, "size3", sum(small[k] for k in allowed), "size4", sum(large[k] for k in allowed))
    print("guaranteed additions", ["/".join(k) for k in sorted(set(source)-past) if source[k] == ALL])
    print("one-pair template lacks support in", (ALL ^ source[core(TEMPLATE)]).bit_count(), "sources")
