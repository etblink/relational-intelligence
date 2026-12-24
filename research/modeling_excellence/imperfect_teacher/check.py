"""Second computation by outcome enumeration and sets. No candidate imports."""
from collections import Counter
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import json

if not __debug__:
    raise SystemExit('Assertions required')
root = Path(__file__).resolve().parent
raw = json.loads((root/'results.json').read_bytes())
follow = json.loads((root/'boundary.json').read_bytes())
old = json.loads((root.parent/'priorities/results.json').read_bytes())
T, X = 95, 100
rules=old['hypotheses']+[['conditional',None,None]]
assert rules[T]==['conditional',4,0] and len(rules)==101
ids=range(len(rules))


@lru_cache(None)
def outcomes(b,c):
    # Source 0 and 1 passed. Each of the other three fails on one face of four.
    tally=Counter()
    for dice in product(range(4),repeat=3):
        failed={i for i in (2,3,4) if dice[i-2]==0}
        events=(bool(set(b)&failed), c in failed)
        for order in ((0,1),(1,0)):
            accept=True
            for i in order:
                if events[i]:
                    accept=False
                    break
            assert accept == (not any(events))
        tally[events]+=1
    return tally


def score(b,c,terms,i):
    kind,u,v=rules[i]
    eb,ec,hb,hc,tb,tc=terms
    if i==X:
        cb,cc=4*(eb+max(hb,tb)),4*(ec+max(hc,tc))
    else:
        cb,cc=4*eb+u*hb+v*tb,4*ec+u*hc+v*tc
    if kind=='marginal':
        b,c=(2,3),4
    if kind=='repeat':
        b,c=((0,1) if b==(0,1) else (2,3)),4
    if kind=='any':
        b,c=((0,1) if min(b)<2 else (2,3)),(0 if c<2 else 4)
    first=second=0
    for (bf,cf),n in outcomes(b,c).items():
        first+=n*(cb if bf else cb+cc)
        second+=n*(cc if cf else cc+cb)
    assert (second-first)%4==0
    return (second-first)//4


def teaching(n,t):
    return [score(((2,3),(0,2),(0,1))[n],4,t,i) for i in ids]


keys=[]
for mode in range(4):
    for n in range(3):
        for a,b,h,j in product((1,2,3),(1,2,3),(0,1,2),(0,1,2)):
            delay=[(h,j),(0,0),(1,3),(3,1)][mode]
            keys.append([n,a,b,h,j,*delay])
menu=[teaching(k[0],k[1:]) for k in keys]
original=menu[:486]
assert [int(row[T]<0) for row in original]==old['ordinary_labels']+old['free_labels']
design=raw['design']
added=original+[menu[486+j] for j in design['chosen']]
for j,item in zip(design['chosen'],design['questions'],strict=True):
    assert keys[486+j]==item['key']
    assert [menu[486+j][i] for i in (T,X)]==[item['T64'],item['X64']]


def dist(rows,a,b):
    return sum((r[a]>0 and r[b]<0) or (r[a]<0 and r[b]>0) for r in rows)


for name,rs in [('old',original),('new',added)]:
    for i in (T,X):
        for j in ids:
            if i==j:
                continue
            d=dist(rs,i,j)
            assert design[name+'_distances'][str(i)][j]==d
            if name=='new':
                assert d>=3

# Lower bound without optimizing. The three T/X conflicts required by
# a size-three design leave only three votes for the two rival-91 requirements.
assert dist(original,T,X)==0
assert dist(original,T,91)==dist(original,X,91)==1
assert all((row[T]*row[91]<0)+(row[X]*row[91]<0)<=1
           for row in menu[486:] if row[T]*row[X]<0)
assert len(design['chosen'])==4 and len(set(design['chosen']))==4


def mismatches(rows,transcript):
    return {i:{j for j,(row,x) in enumerate(zip(rows,transcript,strict=True))
               if (x=='B' and row[i]<0) or (x=='C' and row[i]>0)} for i in ids}


def survivors(rows,transcript,budget):
    return {int(i):sorted(s) for i,s in mismatches(rows,transcript).items() if len(s)<=budget}


for d in raw['controls']['dropped']:
    j=d['removed']
    ex=d['ambiguity']
    live=survivors(added[:j]+added[j+1:],ex['transcript'],1)
    assert sorted(live)==ex['retained']
    assert live[ex['teacher']]==ex['teacher_errors'] and live[ex['rival']]==ex['rival_errors']
two=raw['controls']['two_errors']
assert sorted(survivors(added,two['transcript'],1))==two['retained']
assert survivors(added,two['transcript'],2)[T]==two['teacher_errors']
for i in (T,X):
    for stage,rs in [('original',original),('added',added)]:
        labels=''.join('C' if row[i]<0 else 'B' for row in rs)
        check=raw['training'][str(i)][stage]
        clean=mismatches(rs,labels)
        assert [k for k,s in clean.items() if len(s)<=1]==check['clean']
        tally=Counter()
        for j,row in enumerate(rs):
            fits={}
            for k,v in clean.items():
                bad=v^{j} if row[k] else v
                if len(bad)<=1:
                    fits[k]=bad
            assert list(fits)==check['clean']
            assert all(v==({j} if row[i] else set()) for v in fits.values())
            tally['costly_located' if row[i] else 'tie_cleared']+=1
        assert check['flips']==tally
        assert check['survivor_sets']==[[check['clean'],len(rs)]]
    flipped=''.join('C' if (row[i]<0)^(j>=486) else 'B' for j,row in enumerate(added))
    assert list(survivors(added,flipped,1))==[X if i==T else T]
    assert follow['grouped_flip_fits'][str(i)]=={str(X if i==T else T):[]}

stats={T:Counter(),X:Counter()}
for b,c in product(combinations(range(5),2),range(5)):
    for t in product((1,2,4),(1,2,4),(0,1,3),(0,1,3)):
        for delays in [(0,2),(2,0)]:
            gaps={a:score(b,c,t+delays,a) for a in (T,X)}
            for action in ('B','C'):
                bad={i for i,g in gaps.items() if g<0 and action=='B' or g>0 and action=='C'}
                for i,counter in stats.items():
                    label='tie' if gaps[i]==0 else 'costly' if i in bad else 'optimal'
                    decisions={'original':['accept','withhold','challenge'][len(bad)],
                               'added':'challenge' if i in bad else 'accept',
                               'copy_T':'accept' if (action=='B')==(gaps[T]>=0) else 'challenge'}
                    for name,decision in decisions.items():
                        counter[' '.join((name,label,decision))]+=1
for i,count in stats.items():
    assert count==raw['transfer']['counts'][str(i)]
for example in raw['transfer']['examples'].values():
    for i,g in example['gaps64'].items():
        assert score(tuple(example['pair']),example['c'],example['terms'],int(i))==g

q=follow['new_question']
larger=menu+[teaching(q[0],q[1:])]
for rs,minimum in [(menu,4),(larger,5)]:
    distances={(i,j):dist(rs,i,j) for i in (T,X) for j in ids if i!=j}
    assert min(distances.values())==minimum
    if rs is menu:
        assert [(i,j) for (i,j),v in distances.items() if v<5]==[(95,90)]
assert survivors(menu,follow['shared_record'],1)=={}
assert survivors(menu,follow['shared_record'],2)=={90:[548,791],95:[62,305]}
print('Verified optimal four-question design, single flips, tie controls and deletion witnesses.')
print('Verified both transfer tables, two-error collision, full-menu repair and grouped error.')
