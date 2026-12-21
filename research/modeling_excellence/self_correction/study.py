"""RI-ME-04. Work in units of one reporting origin, not one answer."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent.parent / 'imperfect_teacher'
spec = importlib.util.spec_from_file_location('me03', BASE/'study.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
SELECTED = json.loads((BASE/'results.json').read_bytes())['design']['chosen']
MENU = list(p.menu())
ARCHIVE = MENU[:486]
BATCH = [MENU[486+j] for j in SELECTED]
POOL = {j:r for j,r in enumerate(MENU[486:]) if j not in SELECTED}
PAIRS = [(a,b) for a in p.TEACHERS for b in p.ALL if a!=b]
SEPARATE = (0,1,2,3)
SINGLE = (0,0,0,0)


def partitions(prefix=(0,)):
    if len(prefix)==4:
        yield prefix
        return
    for x in range(max(prefix)+2):
        yield from partitions(prefix+(x,))


PARTS = list(partitions())
assert len(PARTS)==15
OLD = p.distances(ARCHIVE)


def opposed(row,a,b):
    return row[1][a]*row[1][b]<0


def distance(part,extras=(),shared=False):
    def count(a,b):
        within = {j for j,r in zip(part,BATCH,strict=True) if opposed(r,a,b)}
        more = {0 if shared else i for i in extras if opposed(POOL[i],a,b)}
        return OLD[a,b]+len(within)+len(more)
    return {pair:count(*pair) for pair in PAIRS}


def summarize(d):
    return dict(minimum=min(d.values()),below_three=[[a,b,n] for (a,b),n in d.items() if n<3])


def design():
    before = {''.join(map(str,k)):summarize(distance(k)) for k in PARTS}
    # The one-batch partition minimizes every distance simultaneously.
    need = {ab:3-n for ab,n in distance(SINGLE).items() if n<3}
    state = tuple(need.values())
    paths = {state:()}
    for j,row in POOL.items():
        hits = [opposed(row,*ab) for ab in need]
        if not any(hits):
            continue
        for left,path in list(paths.items()):
            nxt = tuple(max(0,x-hit) for x,hit in zip(left,hits))
            new = path+(j,)
            if nxt not in paths or (len(new),new)<(len(paths[nxt]),paths[nxt]):
                paths[nxt]=new
    chosen = paths[(0,)*len(need)]
    minima = [min(distance(part,chosen).values()) for part in PARTS]
    assert min(minima)>=3
    return dict(before=before, chosen=chosen, after_minima=minima,
                questions=[dict(index=i,key=POOL[i][0],T64=POOL[i][1][p.T],
                                X64=POOL[i][1][p.X]) for i in chosen],
                merged_additions=summarize(distance(SINGLE,chosen,True)))


def labels(rows, a):
    return [1 if g[a]>=0 else -1 for _,g in rows]


def defects(rows, answers):
    wrong = [set() for _ in p.ALL]
    for j,((_,g),answer) in enumerate(zip(rows,answers,strict=True)):
        for i,gap in enumerate(g):
            if gap*answer<0:
                wrong[i].add(j)
    return wrong


def fit(wrong, part, shared=False):
    def origin(j):
        if j<486:
            return j
        if j<490:
            return 486+part[j-486]
        return 490 if shared else j
    # Any four-record block plus the two follow-ups is the largest possible group.
    return tuple(i for i,bad in enumerate(wrong)
                 if len(bad)<=6 and len({origin(j) for j in bad})<=1)


def unknown(wrong):
    union = tuple(sorted(set().union(*(fit(wrong,k) for k in PARTS))))
    assert union==fit(wrong,SINGLE)
    return union


def withdrawal(chosen):
    records=[]
    for omit in chosen:
        other=[POOL[i] for i in chosen if i!=omit]
        rows=ARCHIVE+BATCH+other
        # T on archive and batch, X on the remaining new question.
        transcript=labels(ARCHIVE+BATCH,p.T)+labels(other,p.X)
        bad=defects(rows,transcript)
        live=unknown(bad)
        assert {p.T,p.X}<=set(live)
        records.append(dict(omitted=omit, compatible=live,
                       T_errors=sorted(bad[p.T]), X_errors=sorted(bad[p.X])))
    return records


def histories(rows,a):
    yield 'clean',()
    for i in range(486):
        yield 'old',(i,)
    for n in range(1,5):
        for group in combinations(range(486,490),n):
            yield 'batch',group
    for i in range(490,len(rows)):
        yield 'new',(i,)


def exercise(chosen,a):
    old=ARCHIVE+BATCH
    new=[POOL[j] for j in chosen]
    rows=old+new
    clean=labels(rows,a)
    rival=p.X if a==p.T else p.T
    wrong=defects(rows,clean)
    groups=Counter()
    fits=set()
    for kind,flips in histories(rows,a):
        # Toggle only strict choices. A tie never changes compatibility.
        modified=[s.copy() for s in wrong]
        for f in flips:
            for i,x in enumerate(rows[f][1]):
                if x:
                    modified[i].symmetric_difference_update([f])
        for n in range(len(new)+1):
            prefix=[{j for j in s if j<490+n} for s in modified]
            live=unknown(prefix)
            flat=fit(prefix,SEPARATE)
            assert a in live
            if n==len(new):
                assert live==(a,)
            fits.update((live,flat))
            groups[n,kind,live,flat]+=1

    # Reversal of the entire old batch has the same record as the rival's honest choices.
    reversed_old=clean[:486]+[-v for v in clean[486:490]]
    assert reversed_old==labels(old,rival)
    path=[]
    for n in range(len(new)+1):
        bad=defects(old+new[:n],reversed_old+clean[490:490+n])
        live=unknown(bad)
        path.append(dict(added=n,flat=fit(bad,SEPARATE),known=fit(bad,SINGLE),
                         unknown=live,retracted=rival not in live,
                         merged_new=fit(bad,SINGLE,True)))
        fits.update([live,path[-1]['flat'],path[-1]['merged_new']])
    # If both new observations fail together, falsely calling them separate is unsafe.
    fake=clean[:490]+[-v for v in clean[490:]]
    bad=defects(rows,fake)
    actual=fit(bad,SINGLE,True)
    assumed=unknown(bad)
    assert a in actual
    fits.update([actual,assumed])
    return dict(path=path,truth=a,original_wrong=rival,
                false_separation=dict(shared=actual,claimed_distinct=assumed),
                histories=[dict(added=n,kind=k,aware=x,flat=y,count=v)
                           for (n,k,x,y),v in sorted(groups.items())]), fits


def score(fits,trials):
    outcomes={(a,z):Counter() for a in p.TEACHERS for z in fits}
    eligible=set(p.TEACHERS).union(*fits)
    stops={a:Counter() for a in p.TEACHERS}
    example=None
    for pair,c in product(p.m.PAIRS,p.m.ROOTS):
        triple,=p.m.resolve(p.m.document(pair,c))
        for terms in p.m.test_terms():
            eb,ec,hb,hc,tb,tc=terms
            g={i:p.m.gap(triple,terms,p.m.H[i]) for i in eligible if i!=p.X}
            g[p.X]=p.m.true_gap(pair,c,(eb,ec,max(hb,tb),max(hc,tc),0,0))
            for action in (1,-1):
                decisions={z:p.decide(g,action,z) for z in fits}
                for a in p.TEACHERS:
                    correct='accept' if g[a]*action>=0 else 'challenge'
                    for z,verdict in decisions.items():
                        outcomes[a,z][correct+'_'+verdict]+=1
                        if a in z:
                            assert verdict in (correct,'withhold')
                    n=next(j for j,r in enumerate(trials[a]['path'])
                           if decisions[r['unknown']]!='withhold')
                    stops[a][n]+=1
                if action==1 and g[p.T]>0>g[p.X] and example is None:
                    example=dict(pair=pair,c=c,terms=terms,action='B',T64=g[p.T],X64=g[p.X])
    return dict(example=example,stopping=stops,
                by_fit=[dict(truth=a,fit=z,counts=row) for (a,z),row in sorted(outcomes.items())])


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    d=design()
    trials={}
    fits=set()
    for a in p.TEACHERS:
        trials[a],added=exercise(d['chosen'],a)
        fits.update(added)
    print(json.dumps(dict(design=d,withdrawal=withdrawal(d['chosen']),
                     trials=trials,transfer=score(fits,trials)),indent=2))
