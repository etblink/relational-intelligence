"""Optimize a single matched panel and compare two orders of inquiry."""

from collections import Counter
from itertools import combinations, product

from panels import PAIRS, require
from questions import arrivals
from inquiry import decisive, guarantees, union
from study import mapping_name, stages, write
from views import ANCHORS, MAPS, TRIALS, Population, coverage, members


def fact_name(index):
    axis, pair = divmod(index, len(PAIRS))
    return "AS"[axis] + "".join(str(i+1) for i in PAIRS[pair])


def design(pop):
    subsets = {"all": tuple(range(len(MAPS)))}
    for mode in TRIALS:
        subsets[mode] = tuple(i for i, m in enumerate(MAPS) if coverage(m) == mode)
    rows = []
    for family, candidates in subsets.items():
        tested = []
        for i,(a,panel) in enumerate(zip(pop.left,pop.worlds,strict=True)):
            counts = [pop.full_support[a,pop.right[m][i]].bit_count() for m in candidates]
            tested.append((counts.count(1),max(counts),sum(counts),panel))
        selections = {
            "most_unique": min(tested, key=lambda row:(-row[0],row[1],row[2],row[3])),
            "smallest_worst": min(tested, key=lambda row:(row[1],row[2],-row[0],row[3])),
            "planned_first": tested[pop.actual_indices[ANCHORS[0]]],
        }
        for strategy,(unique,worst,total,panel) in selections.items():
            rows.append((family,strategy,*panel,len(candidates),unique,worst,total))
            print(family,strategy,*panel,"unique",unique,"of",len(candidates),"worst",worst)
    write("design.csv","geometry objective author source actual_maps unique worst total_candidates",rows)


def useful(candidates, yes, masks):
    return {i for i, fact in enumerate(masks) if guarantees(candidates,yes,fact)}


def order_witness(pop, mode, a, b, q, yes, cells, first, second, actual):
    fact0,fact1 = first,second
    if not first < second:
        order_pair = second,first
    else:
        order_pair = first,second
    rows = []
    for (transform,worlds), good, bad in zip(cells.items(),(fact0,fact1),(fact1,fact0),strict=True):
        mask = pop.fact_worlds[bad]
        for value, branch in enumerate((worlds & ~mask, worlds & mask)):
            if not decisive(branch,yes):
                left = next(members(branch & ~yes))
                right = next(members(branch & yes))
                rows.append((mode,q.name,"AS"[q.axis],"".join(str(i+1) for i in q.survivors),
                             "" if q.anchor is None else q.anchor+1,a,b,
                             *(fact_name(i) for i in order_pair),mapping_name(actual),
                             mapping_name(transform),fact_name(good),fact_name(bad),value,
                             *pop.worlds[left],*pop.worlds[right]))
                break
    require(len(rows) == 2, (mode,a,b,q,fact0,fact1))
    return rows


def order(pop):
    queries = tuple(arrivals())
    yes_masks = tuple(sum(1 << i for i,bits in enumerate(pop.bits) if bits & q.needed() == 0)
                      for q in queries)
    rows, witnesses, summary = [], [], []
    facts = tuple(combinations(range(len(pop.fact_worlds)),2))
    for mode,mapping in TRIALS.items():
        actual = MAPS.index(mapping)
        allowed = stages(pop,actual)[1]
        counts = Counter()
        totals = Counter()
        candidates_for_witness = {}
        for (a,b), observed in pop.actual_groups(actual).items():
            cells = pop.consistent(a,b,allowed)
            if len(cells) != 2:
                continue
            both = union(cells.values())
            count = observed.bit_count()
            for q, yes in zip(queries,yes_masks,strict=True):
                if decisive(both,yes):
                    continue
                left,right = (useful(cell,yes,pop.fact_worlds) for cell in cells.values())
                if not left or not right:
                    continue
                totals[q.name,"full_calibration_first"] += count
                if left & right:
                    totals[q.name,"full_fact_first"] += count
                left_only,right_only = left-right,right-left
                if left_only and right_only:
                    totals[q.name,"some_two_fact_archive"] += count
                    for first,second in product(sorted(left_only),sorted(right_only)):
                        f,g = sorted((first,second))
                        key = q.name,f,g
                        counts[key] += count
                        candidates_for_witness.setdefault(key,(a,b,q,yes,cells,first,second))
        for family in ("fresh","linked"):
            for i,j in facts:
                rows.append((mode,family,fact_name(i),fact_name(j),counts[family,i,j]))
            largest = max(counts[family,i,j] for i,j in facts)
            num_winning = sum(counts[family,i,j] > 0 for i,j in facts)
            f,g = next((i,j) for i,j in facts if counts[family,i,j] == largest)
            if largest:
                witnesses.extend(order_witness(pop,mode,*candidates_for_witness[family,f,g],actual))
            summary.append((mode,family,*(totals[family,name] for name in
                                          ("full_calibration_first","full_fact_first","some_two_fact_archive")),
                            num_winning,fact_name(f) if largest else "",
                            fact_name(g) if largest else "",largest))
            print(mode,family,"full in respective orders",totals[family,"full_calibration_first"],
                  totals[family,"full_fact_first"],"some pair",totals[family,"some_two_fact_archive"],
                  "fixed policies with an advantage",num_winning,"largest",largest)
    write("order.csv","geometry family check1 check2 additional_guarantees",rows)
    write("order_summary.csv",
          "geometry family full_calibration_first full_fact_first some_pair positive_policies check1 check2 max_fixed",
          summary)
    write("order_witnesses.csv",
          "geometry family axis kept anchor left right check1 check2 actual_map branch_map good bad bad_reply "
          "author0 source0 author1 source1",witnesses)


def run():
    pop = Population()
    design(pop)
    order(pop)
