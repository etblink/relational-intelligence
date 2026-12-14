"""Calibrate with two matched examples and run the held-out arrival study."""

import csv
from collections import Counter, defaultdict

from panels import require
from questions import arrivals

from inquiry import decisive, inquiry, permanent, union, with_reply
from views import ANCHORS, MAPS, TRIALS, Population, coverage, members


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def mapping_name(mapping):
    order, swap = MAPS[mapping]
    return "".join(str(i+1) for i in order) + ("/swap" if swap else "/same")


def stages(population, actual):
    observations = [population.outputs_for(actual,panel) for panel in ANCHORS]
    return [population.calibration(observations[:n]) for n in range(3)]


def calibration_results(population):
    census = Counter()
    anchors = []
    for actual, transform in enumerate(MAPS):
        family = coverage(transform)
        allowed = stages(population,actual)
        require([x.bit_count() for x in allowed] == [48,2,1] and allowed[-1] == 1 << actual,
                transform)
        chosen = population.outputs_for(actual, ANCHORS[0])
        full = population.calibration([chosen], shared_only=False)
        anchors.append((mapping_name(actual),family,allowed[1].bit_count(),full.bit_count(),
                        allowed[2].bit_count()))
        for a,b in zip(population.left,population.right[actual],strict=True):
            shared = population.star_support[a & 255,b & 255]
            unrestricted = population.full_support[a,b]
            require(shared & 1 << actual and unrestricted & 1 << actual
                    and shared.bit_count() >= 2 and not (unrestricted & ~shared), (actual,a,b))
            census[family,"spokes",shared.bit_count()] += 1
            census[family,"all",unrestricted.bit_count()] += 1
    write("anchors.csv","true_map geometry first_spokes first_all two_spokes",anchors)
    write("calibration.csv","geometry data maps panel_map_combinations",
          ((*key,count) for key,count in sorted(census.items())))
    print("two designed anchors identify every map using shared comparisons")
    for mode in ("spokes","all"):
        single = sum(n for (f,d,k),n in census.items() if d == mode and k == 1)
        print(mode,"unique from one",single,"of",48*len(population.worlds))


def note(row, panel_set, positives, observed):
    size = observed.bit_count()
    require(panel_set and not (observed & ~panel_set), "true world outside candidates")
    row["cases"] += size
    if not decisive(panel_set, positives):
        row["open"] += size
    elif panel_set & positives:
        row["approve"] += size
    else:
        row["reject"] += size


def score_guess(row, guess, positives, observed):
    row["cases"] += observed.bit_count()
    if not decisive(guess, positives):
        row["open"] += observed.bit_count()
    elif guess & positives:
        row["wrong"] += (observed & ~positives).bit_count()
    else:
        row["wrong"] += (observed & positives).bit_count()


def witness(pop, actual, left, right, q, observed, true_cell, cells, positives, archive_first,
            required, category, result):
    key = category,q.name
    if key in result:
        return
    # Keep one realized panel and one admissible rival that reverses the answer.
    candidates = observed if not required else observed & required
    if not candidates:
        return
    for i in members(candidates):
        truth = bool((1 << i) & positives)
        for t, cell in sorted(cells.items()):
            rivals = cell & (~positives if truth else positives)
            if required:
                rivals &= true_cell & required
                if rivals and t != actual:
                    continue
                for j in archive_first:
                    comparison = pop.fact_worlds[j]
                    rivals = with_reply(rivals,comparison,bool((1 << i) & comparison))
            if not rivals:
                continue
            j = next(members(rivals))
            result[key] = (category,q.name,"AS"[q.axis],"".join(str(k+1) for k in q.survivors),
                           "" if q.anchor is None else q.anchor+1,left,right,
                           mapping_name(actual),*pop.worlds[i],int(truth),
                           mapping_name(t),*pop.worlds[j],int(not truth))
            return


def run_trial(pop, mode, actual, queries, positives, permitted):
    allowed = stages(pop,actual)
    totals = defaultdict(Counter)
    maps_seen = Counter()
    policy = defaultdict(Counter)
    guessed = defaultdict(Counter)
    examples = {}
    right_memory = {}
    for (left,right), observed in pop.actual_groups(actual).items():
        count = observed.bit_count()
        left_set = pop.left_index[left]
        views = [pop.consistent(left,right,t) for t in allowed]
        fused = [union(cells.values()) for cells in views]
        known = views[2][actual]
        require(fused[2] == known and all((observed & ~cell) == 0 for cell in fused), "truth")
        for n,cells in enumerate(views):
            maps_seen[n,len(cells),"records"] += 1
            maps_seen[n,len(cells),"panels"] += count
        if right not in right_memory:
            right_memory[right] = [pop.right_only(right,t) for t in allowed]
        transfer = right_memory[right]
        named_guess = next(iter(views[1].values()))
        for q, yes, legal in zip(queries,positives,permitted,strict=True):
            family = q.name
            note(totals["left",0,family],left_set,yes,observed)
            for n in range(3):
                note(totals["right",n,family],transfer[n],yes,observed)
                note(totals["both",n,family],fused[n],yes,observed)
            score_guess(guessed[family],named_guess,yes,observed)
            if decisive(fused[1],yes):
                if len(views[1]) > 1:
                    policy[family]["definite_with_two_maps"] += count
                continue
            row = policy[family]
            row["open"] += count
            row["actual_map_settles"] += decisive(known,yes)*count
            check, identify, cal_first, fact_first, branches = inquiry(views[1],yes,legal,pop.fact_worlds)
            one_fact = check is not None
            reverse = fact_first is not None
            require(not reverse or cal_first, "order cannot make calibration-first worse")
            row["one_fact"] += one_fact*count
            row["one_calibration"] += identify*count
            row["either"] += (one_fact and identify)*count
            row["calibration_then_fact"] += cal_first*count
            row["fact_then_calibration"] += reverse*count
            row["both_needed"] += (cal_first and not (one_fact or identify))*count
            irrecoverable = permanent(known,yes,legal,pop.fact_worlds) & observed
            row["permanent"] += irrecoverable.bit_count()
            # The actual oracle replies are applied only after the policies
            # have been chosen. The cohort splits by the selected bit.
            checks = ([] if check is None else [(fused[1],check)])
            if cal_first:
                checks.extend((cell,branches[t]) for t,cell in views[1].items() if branches[t] is not None)
            if reverse:
                checks.extend((cell,fact_first) for cell in views[1].values())
            for cell, pick in checks:
                for answer in (False,True):
                    after = with_reply(cell,pop.fact_worlds[pick],answer)
                    require(decisive(after,yes), (mode, left, right, q, pick))
            if identify and not one_fact:
                case = "match_only"
            elif one_fact and not identify:
                case = "fact_only"
            elif cal_first and not (one_fact or identify):
                case = "both_needed" if reverse else "match_first"
            elif irrecoverable:
                case = "permanent"
            else:
                continue
            witness(pop,actual,left,right,q,observed,known,views[1],yes,
                    legal,irrecoverable if case == "permanent" else 0,case,examples)
    return totals,maps_seen,policy,guessed,examples


def run():
    pop = Population()
    require(len(pop.worlds) == 2704 and len(pop.left_index) == 400
            and all(len(d) == 625 for d in pop.right_index),"population or message count")
    print("400 left and 625 right observation records")
    calibration_results(pop)
    queries = tuple(arrivals())
    yes = tuple(sum(1 << i for i,bits in enumerate(pop.bits) if not (bits & q.needed())) for q in queries)
    legal = tuple(tuple(f.bit_length()-1 for f in q.archive("retired")) for q in queries)
    rows,counts,policies,guesses,examples = [],[],[],[],[]
    policy_fields = ("open definite_with_two_maps actual_map_settles one_fact one_calibration either "
                     "calibration_then_fact fact_then_calibration both_needed permanent").split()
    for mode, mapping in TRIALS.items():
        actual = MAPS.index(mapping)
        totals,maps_seen,policy,guessed,witnesses = run_trial(pop,mode,actual,queries,yes,legal)
        rows.extend((mode,*k,*(v[f] for f in ("cases","reject","approve","open")))
                    for k,v in sorted(totals.items()))
        counts.extend((mode,n,live,maps_seen[n,live,"records"],maps_seen[n,live,"panels"])
                      for n,live in sorted({(n,live) for n,live,_ in maps_seen}))
        policies.extend((mode,k,*(v[f] for f in policy_fields)) for k,v in sorted(policy.items()))
        guesses.extend((mode,k,*(v[f] for f in ("cases","wrong","open"))) for k,v in sorted(guessed.items()))
        examples.extend((mode,*v) for _,v in sorted(witnesses.items()))
        for f in ("fresh","linked"):
            print(mode,f,"joint open by stage",[totals["both",n,f]["open"] for n in range(3)])
            print("first feasible map guesses",dict(guessed[f]))
            print("guarantees",[(k,policy[f][k]) for k in policy_fields])
    write("scores.csv","geometry views anchors family cases reject approve open",rows)
    write("maps.csv","geometry anchors maps records panels",counts)
    write("policy.csv","geometry family "+" ".join(policy_fields),policies)
    write("guess.csv","geometry family cases wrong open",guesses)
    write("witnesses.csv",
          "geometry category family axis kept anchor left right map0 author0 source0 answer0 map1 author1 source1 answer1",
          examples)
