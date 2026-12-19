"""Separate scoring over complete outputs. The learner sees only chosen answers."""
from itertools import product
from learner import learn


def need(ok, msg):
    if not ok:
        raise AssertionError(msg)


def monotone(table,n):
    return all(not a or b for x,row in enumerate(table) for i in range(n)
               for a,b in zip(row,table[x | (1<<i)]))


def score(table,snapshot,points):
    q,truth,unknown = snapshot
    correct = unresolved = wrong = 0
    for x in points:
        for i,value in enumerate(table[x]):
            if (unknown[i]>>x)&1:
                unresolved += 1
            elif bool((truth[i]>>x)&1)==value:
                correct += 1
            else:
                wrong += 1
    need(not wrong,'wrong definite')
    return dict(correct=correct,unresolved=unresolved,wrong=wrong)


def assess(n,m,oracle):
    reads = {}
    runs = {}
    for name in ('fixed','adaptive','low'):
        seen = {}
        def ask(x):
            need(x not in seen,'duplicate')
            seen[x] = oracle(x)
            return seen[x]
        runs[name] = learn(n,m,ask,name=='adaptive',name=='low')
        reads[name] = seen
    points = set(range(1<<n))
    top = (1<<n)-1
    table = [oracle(x) for x in range(top+1)]
    need(monotone(table,n),'nonmonotone')
    border = set()
    supports = []
    for j in range(m):
        minima = []
        for x,row in enumerate(table):
            adjacent = [x^(1<<k) for k in range(n) if bool(x & (1<<k))==row[j]]
            if all(table[y][j]!=row[j] for y in adjacent):
                border.add(x)
                if row[j]:
                    minima.append(x)
        supports.append(minima)
    initial = runs['fixed'][0]
    need(initial==runs['adaptive'][0],'initial')
    unseen = points-set(initial[0])
    # If no deletion alone disabled the flag, predict it survives jointly.
    baseline = [tuple(table[top][j] and all(table[top^(1<<k)][j]
                      for k in range(n) if not x & (1<<k))
                      for j in range(m)) for x in range(top+1)]
    bad = [(x,j) for x in sorted(unseen) for j in range(m) if baseline[x][j]!=table[x][j]]
    need(all(baseline[x][j] for x,j in bad),'unexpected false negative')
    common = points-set(runs['fixed'][1][0])-set(runs['adaptive'][1][0])
    result = dict(single_unseen=score(table,initial,unseen),union_wrong=len(bad),
                  union_first_error=bad[0] if bad else None,supports=supports,
                  boundary=sorted(border),common_masks=len(common))
    for name,(start,budget,final,found) in runs.items():
        need(found==supports and border<=set(final[0]),'boundary')
        need(all(table[x]==answer for x,answer in reads[name].items()),'changed oracle')
        need(score(table,final,points)['correct']==len(points)*m,'incomplete')
        # Directly reconstruct the two extremal completions at each checkpoint.
        for q,t,u in (start,budget):
            for x in points:
                for j in range(m):
                    low = any((y & x)==y and table[y][j] for y in q)
                    high = not any((y & x)==x and not table[y][j] for y in q)
                    need(low==bool(t[j]&(1<<x)) and (low!=high)==bool(u[j]&(1<<x)),
                         'completion')
        result[name] = dict(trace=final[0],budget=len(budget[0]),
                            common=score(table,budget,common),
                            unasked=score(table,budget,points-set(budget[0])))
    all_common = common-set(runs['low'][1][0])
    result['all_common_masks'] = len(all_common)
    for name in runs:
        result[name]['all_common'] = score(table,runs[name][1],all_common)
    return result


def controls():
    # Two monotone worlds agree on the full set and both single deletions.
    worlds = [[(bool(x),) for x in range(4)],[(True,)]*4]
    need(all(monotone(w,2) for w in worlds) and worlds[0][1:]==worlds[1][1:]
         and worlds[0][0]!=worlds[1][0],'twin')
    need(not monotone([(True,),(False,)],1),'nonmonotone')
    for x,y in product((False,True),repeat=2):
        intermediate = x and y
        direct = (x and y, x and y)
        mediated = (intermediate,intermediate)
        need(direct==mediated,'equivalent')
    need(assess(2,1,lambda x:(x==3,))['union_wrong']==0,'conjunction')
