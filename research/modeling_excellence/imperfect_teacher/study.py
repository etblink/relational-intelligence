"""RI-ME-03. Positive gap favors B. All gap units are 1/64."""
from collections import Counter
from itertools import product, combinations
from pathlib import Path
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent.parent / 'priorities'
spec = importlib.util.spec_from_file_location('me02', BASE/'study.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
T = m.H.index(m.T)
X = len(m.H)
TEACHERS = (T, X)
ALL = range(X + 1)


def gaps(pair, c, terms):
    triple, = m.resolve(m.document(pair, c))
    eb,ec,hb,hc,tb,tc = terms
    costs = [m.gap(triple, terms, h) for h in m.H]
    outside = (eb,ec,max(hb,tb),max(hc,tc),0,0)
    return costs + [m.true_gap(pair, c, outside)]


def menu():
    for mode,n,eb,ec,hb,hc in product(range(4),range(3),range(1,4),range(1,4),range(3),range(3)):
        tb,tc = ((hb,hc),(0,0),(1,3),(3,1))[mode]
        terms = (eb,ec,hb,hc,tb,tc)
        yield (n,*terms),gaps(m.TRAIN[n],4,terms)


def distances(rows):
    return {(a,b):sum(g[a]*g[b]<0 for _,g in rows) for a in TEACHERS for b in ALL if a!=b}


def shortest(original, extra):
    old = distances(original)
    pairs = [k for k in old if old[k]<3]
    start = tuple(3-old[k] for k in pairs)
    best = {start:()}
    for j,(_,g) in enumerate(extra):
        hits = [g[a]*g[b]<0 for a,b in pairs]
        if not any(hits):
            continue
        # At a given prefix only the best path to each deficit vector matters.
        for state,path in list(best.items()):
            nxt = tuple(max(0,x-y) for x,y in zip(state,hits))
            new = path+(j,)
            if nxt not in best or (len(new),new)<(len(best[nxt]),best[nxt]):
                best[nxt] = new
    chosen = best[(0,)*len(pairs)]
    rows = original + [extra[j] for j in chosen]
    updated = distances(rows)
    assert min(updated.values())>=3
    return dict(chosen=chosen, questions=[dict(key=extra[j][0], T64=extra[j][1][T],
                X64=extra[j][1][X]) for j in chosen], states=len(best),
                close=[[a,b,old[a,b],updated[a,b]] for a,b in pairs],
                old_distances={a:[old.get((a,b)) for b in ALL] for a in TEACHERS},
                new_distances={a:[updated.get((a,b)) for b in ALL] for a in TEACHERS})


def fit(rows, answers):
    # A tie never counts against a rule. No privileged teacher index here.
    defects = [[] for _ in ALL]
    for j,((_,g),chosen) in enumerate(zip(rows,answers,strict=True)):
        for i,x in enumerate(g):
            if x*chosen < 0:
                defects[i].append(j)
    return {i:js for i,js in enumerate(defects) if len(js)<=1}


def audit(rows, teacher):
    answers = [1 if g[teacher]>=0 else -1 for _,g in rows]
    live = fit(rows,answers)
    tally, sets = Counter(),Counter()
    for j,(_,g) in enumerate(rows):
        answers[j] *= -1
        survivors = fit(rows,answers)
        answers[j] *= -1
        assert teacher in survivors
        sets[tuple(survivors)] += 1
        common = set.intersection(*(set(a) for a in survivors.values()))
        possible = set.union(*(set(a) for a in survivors.values()))
        truth = {j} if g[teacher]!=0 else set()
        assert common<=truth<=possible
        if truth:
            tally['costly_located' if common else 'costly_unresolved']+=1
        else:
            tally['tie_cleared' if not possible else 'tie_unresolved']+=1
    return dict(clean=list(live), flips=dict(tally),
                survivor_sets=[(ids,n) for ids,n in sorted(sets.items())])


def ambiguous(rows,a,b):
    # Construct a transcript compatible with either of two rules if one item
    # is dropped, or with a misleading rival when a second error occurs.
    opp = [j for j,(_,g) in enumerate(rows) if g[a]*g[b]<0]
    assert len(opp) in (2,3)
    chosen = []
    for j,(_,g) in enumerate(rows):
        x = (g[a] if j==opp[0] else g[b]) if j in opp else (g[a] or g[b])
        chosen.append(1 if x>=0 else -1)
    live = fit(rows,chosen)
    assert b in live and (a in live)==(len(opp)==2)
    return dict(teacher=a,rival=b,oppositions=opp,teacher_errors=opp[1:],
                rival_errors=opp[:1],retained=list(live),
                transcript=''.join('B' if x==1 else 'C' for x in chosen))


def controls(rows):
    dropped = []
    for i in range(486,len(rows)):
        reduced = rows[:i]+rows[i+1:]
        a,b = next(k for k,d in distances(reduced).items() if d==2)
        dropped.append(dict(removed=i,ambiguity=ambiguous(reduced,a,b)))
    a,b = next(k for k,d in distances(rows).items() if d==3)
    return dict(dropped=dropped,two_errors=ambiguous(rows,a,b))


def decide(g, action, ids):
    if not ids:
        return 'conflict'
    wrong = [g[i]*action<0 for i in ids]
    if all(wrong):
        return 'challenge'
    return 'withhold' if any(wrong) else 'accept'


def transfer(histories, bad):
    # Fit once, never include either proposed action in the record.
    groups = {a:{stage:tuple(set(tuple(x) for x,_ in result['survivor_sets']) |
                    {tuple(result['clean'])}) for stage,result in stages.items()}
              for a,stages in histories.items()}
    needed = sorted({i for stages in groups.values() for sets in stages.values()
                     for ids in sets for i in ids} | set(bad['retained']))
    counters = {a:Counter() for a in TEACHERS}
    examples = {}
    for p,c in product(m.PAIRS,m.ROOTS):
        triple, = m.resolve(m.document(p,c))
        for t in m.test_terms():
            eb,ec,hb,hc,tb,tc=t
            g = {i:m.gap(triple,t,m.H[i]) for i in needed if i!=X}
            g[X] = m.true_gap(p,c,(eb,ec,max(hb,tb),max(hc,tc),0,0))
            assert g[T] == m.true_gap(p,c,t)
            for action in (1,-1):
                ex = dict(pair=p,c=c,terms=t,action='B' if action==1 else 'C',
                          gaps64=g)
                if g[X]*g[T]<0 and action*g[T]>0:
                    examples.setdefault('strict_conflict',ex)
                if action*g[bad['teacher']]>=0 and decide(g,action,bad['retained'])=='challenge':
                    examples.setdefault('false_challenge_after_two_errors',ex)
                    if action*g[bad['teacher']]>0:
                        examples.setdefault('strict_false_challenge_after_two_errors',ex)
                for a in TEACHERS:
                    truth = 'costly' if action*g[a]<0 else 'tie' if not g[a] else 'optimal'
                    row = counters[a]
                    baseline = 'accept' if (g[T]>=0)==(action==1) else 'challenge'
                    row['copy_T',truth,baseline]+=1
                    for stage,fits in groups[a].items():
                        verdicts={decide(g,action,ids) for ids in fits}
                        assert 'conflict' not in verdicts
                        assert ('challenge' not in verdicts or truth=='costly')
                        assert ('accept' not in verdicts or truth!='costly')
                        if stage=='added':
                            assert verdicts=={'challenge' if truth=='costly' else 'accept'}
                        # Summarize all distinct fits. Count a case once even when
                        # the same decision follows from different histories.
                        row[stage,truth,'/'.join(sorted(verdicts))]+=1
    return dict(examples=examples,counts={a:{' '.join(k):n for k,n in sorted(row.items())}
                                         for a,row in counters.items()})


def main():
    if not __debug__:
        raise SystemExit('Assertions required')
    menu_rows = list(menu())
    original, extra = menu_rows[:486],menu_rows[486:]
    frozen = json.loads((BASE/'results.json').read_bytes())
    labels = frozen['ordinary_labels']+frozen['free_labels']
    assert all(int(g[T]<0)==int(g[X]<0)==y for (_,g),y in zip(original,labels,strict=True))
    plan = shortest(original,extra)
    extended = original+[extra[j] for j in plan['chosen']]
    controls_out = controls(extended)
    histories = {a:dict(original=audit(original,a),added=audit(extended,a)) for a in TEACHERS}
    print(json.dumps(dict(design=plan,controls=controls_out,training=histories,
                          transfer=transfer(histories,controls_out['two_errors'])),indent=2))


if __name__=='__main__':
    main()
