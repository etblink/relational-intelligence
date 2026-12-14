"""Check the counting bound and mixtures of the two pairing policies."""

import csv
from collections import Counter
from itertools import combinations

from verify import require, read, cells, old_checks, archive, PAIRS


def distances(first, second, archived):
    changed = frozenset(i for i, (a,b) in enumerate(zip(first, second, strict=True)) if a != b)
    blocked = sum(not changed.intersection(archived[i]) for i in changed)
    return len(changed), blocked


def partner_map(cell_groups, total):
    partner = list(range(total))
    for members in cell_groups.values():
        if len(members) == 2:
            a,b = members
            partner[a] = b
            partner[b] = a
    return partner


def squares(first, both):
    seen = set()
    for i in range(len(first)):
        if i in seen or first[i] == i:
            continue
        j,k = first[i],both[i]
        other = both[j]
        square = (i,j,k,other)
        require(len(set(square)) == 4 and not seen.intersection(square)
                and first[k] == other and first[other] == k and both[k] == i and both[other] == j, square)
        seen.update(square)
        yield square


def run():
    records = read("encodings.csv")
    fields = [old_checks((r["author"],r["source"])) for r in records]
    archived = [archive(pair,"retired") for _ in range(2) for pair in PAIRS]
    semantic = cells(records,"withdrawal")
    counts = Counter()
    for group in semantic.values():
        for i,j in combinations(group,2):
            distance, blocked = distances(fields[i],fields[j],archived)
            require(distance >= 4 and 2*distance+blocked >= 12, (i,j,distance,blocked))
            counts[distance,blocked] += 1
    print("all",sum(counts.values()),"pairs within withdrawal classes satisfy both inequalities")
    print("distance and archive-indistinguishable differences",sorted(counts.items()))

    first_cells,both_cells = cells(records,"list_first"),cells(records,"table_both")
    first,both = partner_map(first_cells,len(records)),partner_map(both_cells,len(records))
    groups = list(squares(first,both))
    require(len(groups) == 328, "square count")
    totals = []
    for region in groups:
        row = []
        for choice in (first,both):
            contributions = [distances(fields[i],fields[choice[i]],archived) for i in region]
            row.append(tuple(map(sum,zip(*contributions,strict=True))))
        require(row == [(16,16),(24,0)], (region,row))
        require(len({records[i]["withdrawal"] for i in region}) == 1, region)
        totals.append(row)

    score = []
    for switched in range(len(groups)+1):
        # Each of the disjoint four-panel sets gets two messages.
        contributions = (row[int(i < switched)] for i,row in enumerate(totals))
        unknown, hidden = map(sum,zip(*contributions,strict=True))
        messages = len(records)-2*len(groups)
        require(messages == 2048 and 2*unknown+hidden == 2*7872 and unknown >= 5248, switched)
        score.append((switched,messages,unknown,hidden,unknown-hidden))
    expected = {"list_first": score[0], "table_both": score[-1]}
    for name,(_,_,unknown,hidden,_) in expected.items():
        rows = [r for r in read("scores.csv") if r["memory"] == name and r["family"] == "fresh"
                and r["archive"] == "retired"]
        require(sum(int(r["cases"])-int(r["definite_before"]) for r in rows) == unknown
                and sum(int(r["open_after_all"]) for r in rows) == hidden, name)

    with open("tradeoff.csv","w",newline="",encoding="utf-8") as f:
        write = csv.writer(f,lineterminator="\n")
        write.writerow(("squares_using_two_flips","states","initial_open","archive_open","repaired"))
        write.writerows(score)
    print("attained",len(score),"points on the bound including",score[0],"and",score[-1])
