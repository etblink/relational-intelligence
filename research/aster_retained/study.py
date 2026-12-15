"""Aster retained-cell study; uses pinned original infer.py, no LAB-0."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import infer
import json

P = tuple(''.join(x) for x in product('01', repeat=4))
PAIRS = tuple(combinations_with_replacement(P, 2))

@lru_cache(None)
def costs(row, q=None):
    def mismatch(p):
        if q is not None and p[0] != q:
            return 2
        return sum(a != '?' and a != b for a,b in zip(row,p))
    c = {p:mismatch(p) for p in P}
    return tuple(min(c[a],c[b]) for a,b in PAIRS)

@lru_cache(None)
def oracle(history, target):
    # Literal minimum disagreement census, not bit-mask intersection.
    total = tuple(map(sum, zip(*(costs(row) for row in history))))
    return tuple(q for q in '01' if any(a+b<=1 for a,b in zip(total,costs(target,q))))

@lru_cache(None)
def candidate(history,target):
    got = tuple(q for q,m in zip('01',infer.alternatives(infer.history_state(history),target)) if m)
    assert got == oracle(history,target), (history,target,got,oracle(history,target))
    return got

def edit(history,i,j,v):
    return tuple(row[:j]+v+row[j+1:] if k==i else row for k,row in enumerate(history))

def flip(s,i):
    return s[:i]+str(1-int(s[i]))+s[i+1:]

def run():
    counts = Counter()
    example = None
    for p in P[:8]:
        split = 'development' if p<'0100' else 'heldout'
        q = ''.join(str(1-int(b)) for b in p)
        for where in combinations(range(6),3):
            clean = tuple(p if i in where else q for i in range(6))
            for actual in (p,q):
                for err in range(-1,27):
                    old = clean if not 0<=err<24 else edit(clean,err//4,err%4,str(1-int(clean[err//4][err%4])))
                    target = '?'+actual[1:]
                    if err>=24: target=flip(target,err-23)
                    # Target is supplied only after acquisition schedule determined by old Q.
                    for mode in ('guided','fixed'):
                        schedule = infer.select_cells(''.join(x[0] for x in old),'guided') if mode=='guided' else tuple('XXYYZZ')
                        retained = infer.read(old,schedule)
                        assert sum(c!='?' for r in retained for c in r)==12
                        initial = candidate(retained,target)
                        assert actual[0] in initial
                        counts[split,mode,'no_edit','definite' if len(initial)==1 else 'open']+=1
                        for i,c in enumerate(schedule):
                            j='QXYZ'.index(c)
                            withdrawn=edit(retained,i,j,'?')
                            repaired=edit(withdrawn,i,j,clean[i][j])
                            w=candidate(withdrawn,target); r=candidate(repaired,target)
                            assert actual[0] in w and actual[0] in r
                            assert set(initial)<=set(w)
                            for stage,out in [('withdraw',w),('replace',r)]:
                                counts[split,mode,stage,'definite' if len(out)==1 else 'open']+=1
                                if len(initial)==1 and initial!=out:
                                    counts[split,mode,stage,'stale_unwarranted']+=1
                                    if example is None and split=='heldout' and mode=='guided':
                                        example=dict(retained=retained,target=target,cell=(i+1,c),old_answer=initial,active_answer=out,stage=stage,actual=actual[0],replacement=clean[i][j])
                                if initial==out: counts[split,mode,stage,'unchanged']+=1
                            if len(w)>1 and len(r)==1: counts[split,mode,'replace','recovered']+=1
                            if retained[i][j]!=clean[i][j]: counts[split,mode,'replace','changed_bit']+=1
    # Constant controls, clean full historical records: no false need for a second profile.
    for p in P:
        old=(p,)*6; target='?'+p[1:]
        assert not infer.refutation(old) and p[0] in candidate(old,target)
    # No-history comparator: all eight fresh companion strings leave Q open.
    for xyz in product("01", repeat=3):
        assert candidate(("????",)*6,"?"+"".join(xyz))==("0","1")
    # Previously documented out-of-model counterexample, same observations, opposite Q.
    assert candidate(('0000',)*3+('1111',)*3,'?000')==('0',)
    assert candidate(('????',)*6,'?000')==('0','1')
    print(json.dumps({'counts':{'/'.join(k):v for k,v in sorted(counts.items())},'example':example,'distinct_checked_inputs':candidate.cache_info().currsize,'out_of_model':{'history':['0000']*3+['1111']*3,'target':'?000','two_profile':'0','third_profile':'1000','actual_Q':'1','unrestricted':'open'}},indent=2))

if __name__=='__main__': run()
