"""Reconstruct local views and decisions from literal identity strings."""

import csv
from collections import Counter, defaultdict
from itertools import combinations, permutations, product

REPORTS = tuple(range(5))
EDGES = tuple(combinations(REPORTS,2))
REFERENCE = tuple((0,i) for i in REPORTS[1:])
LEFT = ((1,2),)
RIGHT = ((1,2),(3,4))
ANCHORS = (("00011","00101"),("01111","00000"))
MAPS = tuple((perm,axes) for suffix in permutations(REPORTS[1:])
             for perm in [(0,)+suffix] for axes in ((0,1),(1,0)))
MAP_NAMES = tuple("".join(str(i+1) for i in p) + ("/swap" if axes[0] else "/same")
                  for p,axes in MAPS)
TRIALS = {"overlap":"13254/swap","complementary":"14253/swap"}
FACT_NAMES = tuple(axis + "".join(str(i+1) for i in pair) for axis in "AS" for pair in EDGES)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def read(file):
    with open(file,newline="",encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def normalized(s):
    names = {}
    return "".join(str(names.setdefault(c,len(names))) for c in s)


def examine(panel, mapping, extras):
    permutation, axes = mapping
    replies = []
    for edges in (REFERENCE,extras):
        for axis in axes:
            column = panel[axis]
            replies.extend(column[permutation[a]] == column[permutation[b]] for a,b in edges)
    return sum(2**i for i,value in enumerate(replies) if value)


def literal_queries():
    results = []
    for kept in EDGES:
        for axis in (0,1):
            results.append(("fresh",axis,kept,None))
            results.extend(("linked",axis,kept,i) for i in REPORTS if i not in kept)
    return results


def literal_answer(panel, query):
    family, axis, kept, link = query
    active = [[column[i] for i in kept] + ["new"] for column in panel]
    if family == "fresh":
        return len(set(active[axis])) == 3
    active[axis][-1] = panel[axis][link]
    return len(set(active[0])) == len(set(active[1])) == 3


def typed_facts(panel):
    return {10*axis+i for axis,column in enumerate(panel)
            for i,(a,b) in enumerate(EDGES) if column[a] == column[b]}


def archive(query):
    held = query[2]
    return set(i for i in range(20) if not any(j in held for j in EDGES[i%10]))


def buckets(values):
    result = defaultdict(set)
    for i,item in enumerate(values):
        result[item].add(i)
    return result


def add(score, actual, possible, yes, guessed=False):
    score["cases"] += len(actual)
    if not possible.isdisjoint(yes) and not possible.issubset(yes):
        score["open"] += len(actual)
    elif possible.issubset(yes):
        score["approve"] += len(actual)
        score["wrong"] += len(actual-yes)
    else:
        score["reject"] += len(actual)
        score["wrong"] += len(actual & yes)
    if not guessed:
        check(actual.issubset(possible) and score["wrong"] == 0,"literal soundness")


def separators(candidates, yes, facts, allowed):
    # A comparison settles the answer exactly when it differs on every
    # pair of candidates with opposing answers. This avoids the policy
    # implementation's reply-branch calculation.
    choices = set(allowed)
    for a in candidates & yes:
        for b in candidates - yes:
            choices &= facts[a] ^ facts[b]
            if not choices:
                return set()
    return choices


def ambiguous_after(candidates, yes, facts, allowed):
    transcripts = buckets(tuple(sorted(facts[i] & allowed)) for i in sorted(candidates))
    ordered = sorted(candidates)
    worlds = set()
    for indices in transcripts.values():
        cell = {ordered[i] for i in indices}
        if cell & yes and cell - yes:
            worlds.update(cell)
    return worlds


def query_from_row(r):
    return (r["family"],"AS".index(r["axis"]),tuple(int(i)-1 for i in r["kept"]),
            int(r["anchor"])-1 if r["anchor"] else None)


class Literal:
    def __init__(self):
        names = sorted({normalized(s) for s in product("01234",repeat=5)})
        self.worlds = list(product(names,repeat=2))
        self.index = {panel: i for i,panel in enumerate(self.worlds)}
        self.left = [examine(p,MAPS[0],LEFT) for p in self.worlds]
        self.right = [[examine(p,m,RIGHT) for p in self.worlds] for m in MAPS]
        self.left_inverse = buckets(self.left)
        self.right_inverse = list(map(buckets,self.right))
        self.support = defaultdict(set)
        self.spokes = defaultdict(set)
        for m,values in enumerate(self.right):
            for a,b in zip(self.left, values, strict=True):
                self.support[a,b].add(m)
                self.spokes[a%256,b%256].add(m)
        self.questions = literal_queries()
        self.truth = [{i for i,p in enumerate(self.worlds) if literal_answer(p,q)} for q in self.questions]
        self.facts = list(map(typed_facts,self.worlds))

    def geometry(self,m):
        perm,_ = MAPS[m]
        return ("overlap" if any(set(perm[i] for i in edge) == {1,2} for edge in RIGHT)
                else "complementary")

    def anchor_record(self,m,p):
        i = self.index[p]
        return self.left[i],self.right[m][i]

    def calibrated(self,m,matched):
        live = set(range(len(MAPS)))
        for p in ANCHORS[:matched]:
            a,b = self.anchor_record(m,p)
            live &= self.spokes[a%256,b%256]
        return live

    def completions(self,a,b,live):
        return {m: self.left_inverse[a] & self.right_inverse[m][b]
                for m in sorted(live & self.support[a,b])}


def audit_design(ref):
    signatures = Counter()
    row_counts = {}
    for m in range(len(MAPS)):
        mode = ref.geometry(m)
        a,b = ref.anchor_record(m,ANCHORS[0])
        first = len(ref.spokes[a%256,b%256])
        row_counts[MAP_NAMES[m]] = mode, first, len(ref.support[a,b]), len(ref.calibrated(m,2))
        for left,right in zip(ref.left,ref.right[m],strict=True):
            signatures[mode,"spokes",len(ref.spokes[left%256,right%256])] += 1
            signatures[mode,"all",len(ref.support[left,right])] += 1
    for row in read("anchors.csv"):
        check(row_counts[row["true_map"]] == (row["geometry"],int(row["first_spokes"]),
              int(row["first_all"]),int(row["two_spokes"])),row)
    observed = {(r["geometry"],r["data"],int(r["maps"])):int(r["panel_map_combinations"])
                for r in read("calibration.csv")}
    check(signatures == observed,"single-anchor census")
    for row in read("design.csv"):
        selected = [m for m in range(len(MAPS)) if row["geometry"] in ("all", ref.geometry(m))]
        values = []
        for i,p in enumerate(ref.worlds):
            distribution = [len(ref.support[ref.left[i],ref.right[m][i]]) for m in selected]
            values.append((-distribution.count(1),max(distribution),sum(distribution),p))
        if row["objective"] == "planned_first":
            best = values[ref.index[ANCHORS[0]]]
        elif row["objective"] == "most_unique":
            best = min(values)
        else:
            best = min(values,key=lambda t:(t[1],t[2],t[0],t[3]))
        check(best == (-int(row["unique"]),int(row["worst"]),int(row["total_candidates"]),
                      (row["author"],row["source"])) and len(selected) == int(row["actual_maps"]),row)


def audit_modes(ref, reports):
    result = defaultdict(Counter)
    guess = defaultdict(Counter)
    maps = defaultdict(Counter)
    progress = defaultdict(Counter)
    order_stats = defaultdict(Counter)
    per_archive = Counter()
    withheld = {ref.index[p] for p in ANCHORS}
    for trial, actual_name in TRIALS.items():
        actual = MAP_NAMES.index(actual_name)
        calibration = [ref.calibrated(actual,k) for k in range(3)]
        grouped = buckets(zip(ref.left,ref.right[actual],strict=True))
        for (a,b), cohort in grouped.items():
            observed = cohort - withheld
            if not observed:
                continue
            n = len(observed)
            maps_by_stage = [ref.completions(a,b,c) for c in calibration]
            pooled = [set().union(*cells.values()) for cells in maps_by_stage]
            right = [set().union(*(ref.right_inverse[m].get(b,set()) for m in c))
                     for c in calibration]
            left = ref.left_inverse[a]
            first_joint = pooled[1]
            options = maps_by_stage[1]
            true_cell = options[actual]
            probable = next(iter(options.values()))
            for level,branch in enumerate(maps_by_stage):
                counts = maps[trial,level,len(branch)]
                counts["records"] += 1
                counts["panels"] += n
            for query,yes in zip(ref.questions,ref.truth,strict=True):
                family = query[0]
                add(result[trial,"left",0,family],observed,left,yes)
                for k in range(3):
                    add(result[trial,"both",k,family],observed,pooled[k],yes)
                    add(result[trial,"right",k,family],observed,right[k],yes)
                add(guess[trial,family],observed,probable,yes,guessed=True)
                row = progress[trial,family]
                if first_joint.issubset(yes) or first_joint.isdisjoint(yes):
                    if len(options) == 2:
                        row["definite_with_two_maps"] += n
                    continue
                row["open"] += n
                known = true_cell.issubset(yes) or true_cell.isdisjoint(yes)
                row["actual_map_settles"] += n*known
                available = archive(query)
                one_fact = bool(separators(first_joint,yes,ref.facts,available))
                one_calibration = all(cell.issubset(yes) or cell.isdisjoint(yes) for cell in options.values())
                good = [separators(cell,yes,ref.facts,available) for cell in options.values()]
                cal_first = all(good)
                fact_first = bool(set.intersection(*good))
                row["one_fact"] += n*one_fact
                row["one_calibration"] += n*one_calibration
                row["either"] += n*(one_fact and one_calibration)
                row["calibration_then_fact"] += n*cal_first
                row["fact_then_calibration"] += n*fact_first
                row["both_needed"] += n*(cal_first and not (one_fact or one_calibration))
                row["permanent"] += len(observed & ambiguous_after(true_cell,yes,ref.facts,available))
                if len(options) == 2:
                    g0,g1 = [separators(cell,yes,ref.facts,range(20)) for cell in options.values()]
                    stat = order_stats[trial,family]
                    stat["full_calibration_first"] += n*bool(g0 and g1)
                    stat["full_fact_first"] += n*bool(g0 & g1)
                    if g0-g1 and g1-g0:
                        stat["some_pair"] += n
                        for i,j in product(g0-g1,g1-g0):
                            per_archive[trial,family,*sorted((i,j))] += n

    for row in reports["scores"]:
        expected = result[row["geometry"],row["views"],int(row["anchors"]),row["family"]]
        check(all(int(row[key]) == expected[key] for key in ("cases","open","approve","reject")),row)
    for row in reports["guess"]:
        expected = guess[row["geometry"],row["family"]]
        check(all(int(row[key]) == expected[key] for key in ("cases","open","wrong")),row)
    check(len(maps) == len(reports["maps"]),"map rows")
    for row in reports["maps"]:
        expected = maps[row["geometry"],int(row["anchors"]),int(row["maps"])]
        check(all(int(row[key]) == expected[key] for key in ("records","panels")),row)
    for row in reports["policy"]:
        expected = progress[row["geometry"],row["family"]]
        check(all(int(v) == expected[k] for k,v in row.items() if k not in ("geometry","family")),row)
    for row in reports["order"]:
        i,j = sorted(FACT_NAMES.index(row[key]) for key in ("check1","check2"))
        expected = per_archive[row["geometry"],row["family"],i,j]
        check(int(row["additional_guarantees"]) == expected,row)
    for row in reports["order_summary"]:
        trial,family = row["geometry"],row["family"]
        expected = order_stats[trial,family]
        check(all(int(row[k]) == expected[k] for k in
                  ("full_calibration_first","full_fact_first","some_pair")),row)
        scores = [per_archive[trial,family,i,j] for i,j in combinations(range(20),2)]
        check(int(row["positive_policies"]) == sum(k>0 for k in scores)
              and int(row["max_fixed"]) == max(scores),row)
        if max(scores):
            i,j = sorted(FACT_NAMES.index(row[key]) for key in ("check1","check2"))
            check(per_archive[trial,family,i,j] == max(scores),row)


def audit_witnesses(ref):
    for row in read("witnesses.csv"):
        a,b = int(row["left"]),int(row["right"])
        q = query_from_row(row)
        m = MAP_NAMES.index(row["map0"])
        live = ref.calibrated(m,1)
        cells = ref.completions(a,b,live)
        yes = ref.truth[ref.questions.index(q)]
        i,j = (ref.index[row["author"+k],row["source"+k]] for k in ("0","1"))
        other = MAP_NAMES.index(row["map1"])
        check(i in cells[m] and j in cells[other] and (i in yes) != (j in yes)
              and (i in yes) == bool(int(row["answer0"])) and (j in yes) == bool(int(row["answer1"])),row)
        if row["category"] == "permanent":
            permitted = archive(q)
            check(m == other and ref.facts[i] & permitted == ref.facts[j] & permitted,row)
    for row in read("order_witnesses.csv"):
        actual = MAP_NAMES.index(row["actual_map"])
        m = MAP_NAMES.index(row["branch_map"])
        q = query_from_row(row)
        yes = ref.truth[ref.questions.index(q)]
        a,b = int(row["left"]),int(row["right"])
        cell = ref.completions(a,b,ref.calibrated(actual,1))[m]
        i,j = (ref.index[row["author"+k],row["source"+k]] for k in ("0","1"))
        bad, good = (FACT_NAMES.index(row[k]) for k in ("bad","good"))
        check(i in cell and j in cell and i not in yes and j in yes
              and (bad in ref.facts[i]) == (bad in ref.facts[j]) == bool(int(row["bad_reply"]))
              and separators(cell,yes,ref.facts,{bad,good}) == {good},row)


def run():
    ref = Literal()
    check(len(ref.worlds) == 2704 and len(ref.questions) == 80,"domain")
    audit_design(ref)
    print("all calibration counts and optimal designs reproduced")
    keys = ("scores","guess","maps","policy","order","order_summary")
    audit_modes(ref,{key:read(key+".csv") for key in keys})
    print("literal identity checks reproduced both view trials and all 190 fixed archives per trial")
    audit_witnesses(ref)
    print("all saved ambiguity and question-order witnesses have opposing literal outcomes")
