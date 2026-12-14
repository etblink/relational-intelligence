"""Which early probes can guarantee a per-panel storage limit?"""
import csv
from functools import lru_cache
from itertools import product
from infer import check, write
from memory import replies


def load():
    with open("frontier.csv") as f:
        return {r["replies"]:int(r["states"]) for r in csv.DictReader(f)}


def apply(word,i,c):
    return word[:i]+c+word[i+1:]


def choices(costs, budget, worst):
    @lru_cache(None)
    def best(word):
        if costs[word] <= budget:
            return (0,0,-1)
        options = []
        for i,c in enumerate(word):
            if c == "-":
                a,b = (best(apply(word,i,x)) for x in "01")
                high = 1 + max(a[0],b[0])
                total = (1 << word.count("-")) + a[1]+b[1]
                options.append((high,total,i))
        return min(options, key=lambda t:t if worst else (t[1],t[0],t[2]))
    return best


def fixed(costs,n,budget):
    groups = {}
    for word,k in costs.items():
        asked = tuple(i for i,c in enumerate(word) if c != "-")
        groups[asked] = max(k,groups.get(asked,0))
    return min((len(t),t,cap) for t,cap in groups.items() if cap <= budget)


def path(best, actual):
    word = "-"*len(actual)
    steps = []
    while True:
        i = best(word)[2]
        if i < 0:
            return word,steps
        steps.append(i)
        word = apply(word,i,actual[i])


def run():
    costs = load()
    n = len(next(iter(costs)))
    blank = "-"*n
    print("fixed sufficient in all branches", fixed(costs,n,2048))
    output = []
    for name in ("worst","total"):
        best = choices(costs,2048,name == "worst")
        high,total,_ = best(blank)
        counts = []
        leaves = set()
        for y in product("01",repeat=n):
            w,p = path(best,y)
            check(costs[w] <= 2048, "over budget")
            counts.append(len(p))
            leaves.add((w,",".join(map(str,p)),costs[w],1 << w.count("-")))
        check((max(counts),sum(counts)) == (high,total),"tree replay")
        output.extend((name,*r) for r in sorted(leaves))
        print(name,"max",high,"sum",total,"mean",total/len(counts),"leaves",sorted(leaves))
        w,p = path(best,replies())
        print("actual",p,w,costs[w])
    write("schedules.csv","objective terminal probes states rules",output)
