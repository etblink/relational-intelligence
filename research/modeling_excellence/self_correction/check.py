"""Check archived results by recomputing expected costs and matching bit sets.
Uses no study scripts. Same author, fixtures and assumptions.
"""
import json
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise SystemExit('Assertions required')
root=Path(__file__).resolve().parent
read=lambda path: json.loads((root/path).read_bytes())
prior=read('../priorities/results.json')
r=read('results.json')
f=read('format.json')
rules=prior['hypotheses']+[['conditional',None,None]]
T,X=95,100
assert len(rules)==101
pairs=[(a,b) for a in (T,X) for b in range(101) if a!=b]


@lru_cache(None)
def passed(b,c):
    # Among 64 equiprobable outcomes after A passes, count those requiring
    # the second check, with each possible first check.
    ok=[0,0]
    for dice in product(range(4),repeat=3):
        bad={i+2 for i,v in enumerate(dice) if not v}
        ok[0]+=not bad.intersection(b)
        ok[1]+=c not in bad
    return ok


def gap(b,c,terms,i):
    kind,u,v=rules[i]
    eb,ec,hb,hc,tb,tc=terms
    if i==X:
        bc,cc=4*(eb+max(hb,tb)),4*(ec+max(hc,tc))
    else:
        bc,cc=4*eb+u*hb+v*tb,4*ec+u*hc+v*tc
    if kind=='marginal':
        b,c=(2,3),4
    elif kind=='repeat':
        b,c=((0,1) if b==(0,1) else (2,3)),4
    elif kind=='any':
        b,c=((0,1) if b[0]<2 else (2,3)),(0 if c<2 else 4)
    pb,pc=passed(b,c)
    return ((64*cc+pc*bc)-(64*bc+pb*cc))//4


def bits(js):
    return sum(1<<j for j in js)


keys=[]
for mode,n,eb,ec,hb,hc in product(range(5),range(3),range(1,4),range(1,4),range(3),range(3)):
    tb,tc=[(hb,hc),(0,0),(1,3),(3,1),(2,3)][mode]
    keys.append((n,eb,ec,hb,hc,tb,tc))
G=[[gap(((2,3),(0,2),(0,1))[k[0]],4,k[1:],i) for i in range(101)] for k in keys]
assert [int(g[T]<0) for g in G[:486]]==prior['ordinary_labels']+prior['free_labels']
selected=read('../imperfect_teacher/results.json')['design']['chosen']
base=G[:486]+[G[486+j] for j in selected]
old={(a,b):sum(v[a]*v[b]<0 for v in base[:486]) for a,b in pairs}
strict={ab:bits(j for j,g in enumerate(base[486:]) if g[ab[0]]*g[ab[1]]<0)
        for ab in pairs}
partitions=set()
for labels in product(range(4),repeat=4):
    m=list(dict.fromkeys(labels))
    partitions.add(''.join(str(m.index(k)) for k in labels))
assert len(partitions)==15 and partitions==set(r['design']['before'])
simple=r['design']['chosen']
mixed=f['selected']
unused=[j for j in range(729) if j not in selected]
for part in partitions:
    groups=[bits(j for j,x in enumerate(part) if x==h) for h in set(part)]
    count={ab:old[ab]+sum(bool(mask & strict[ab]) for mask in groups) for ab in pairs}
    summary=r['design']['before'][part]
    assert min(count.values())==summary['minimum']
    assert [[a,b,n] for (a,b),n in count.items() if n<3]==summary['below_three']
    assert min(n+sum(G[j+486][a]*G[j+486][b]<0 for j in simple)
               for (a,b),n in count.items())==3

# Enumerate pairs separately from the primary dynamic program. For a possible
# cross-format cause, test if all differences lie inside a union of two supports.
assert not old[T,X]
weak=[ab for ab in pairs if old[ab]<3]
def supports(indices,mixed):
    fs={15,16,32}
    if mixed:
        patterns=[keys[486+i][-2:] for i in selected+list(indices)]
        for tag in set(patterns):
            fs.add(bits(j for j,v in enumerate(patterns) if v==tag))
    return fs


def valid(indices,mix):
    fs=supports(indices,mix)
    covers=[{0},fs,{a|b for a,b in product(fs,repeat=2)}]
    for a,b in weak:
        m=strict[a,b]|bits(4+j for j,i in enumerate(indices) if G[486+i][a]*G[486+i][b]<0)
        if any(m & ~z==0 for z in covers[2-old[a,b]]):
            return False
    return True


for chosen,record,mix in [(simple,r['design'],False),(mixed,f,True)]:
    assert len(chosen)==2
    for i,item in zip(chosen,record['questions'],strict=True):
        assert list(keys[486+i])==item['key']
        assert [G[486+i][t] for t in (T,X)]==[item['T64'],item['X64']]
    good=[j for j in unused if (mix or j<486) and G[486+j][T]*G[486+j][X]<0]
    assert list(next(z for z in combinations(good,2) if valid(z,mix)))==chosen
assert not valid(simple,True)


def encode(rows):
    return [(bits(j for j,g in enumerate(rows) if g[i]>0),
             bits(j for j,g in enumerate(rows) if g[i]<0)) for i in range(101)]


def fit(code,answer,mask,groups):
    ids=[]
    for i,(must_b,must_c) in enumerate(code):
        bad=((must_b & ~answer)|(must_c & answer)) & mask
        if bad.bit_count()<=1 or any((bad & ~group)==0 for group in groups):
            ids.append(i)
    return tuple(ids)


batch=15<<486
new=48<<486
both=encode(base+[G[486+i] for i in simple])
fits=set()
for teacher,other in [(T,X),(X,T)]:
    rec=r['trials'][str(teacher)]
    acts=~both[teacher][1]
    counts=Counter()
    faults=[('clean',0)]+[('old',1<<i) for i in range(486)]
    faults += [('batch',i<<486) for i in range(1,16)]+[('new',1<<i) for i in (490,491)]
    assert len(faults)==504
    for n in range(3):
        mask=(1<<(490+n))-1
        for name,err in faults:
            aware=fit(both,acts^err,mask,[batch])
            flat=fit(both,acts^err,mask,[])
            counts[n,name,aware,flat]+=1
            assert teacher in aware and (n<2 or aware==(teacher,))
            fits.update([aware,flat])
        stage=rec['path'][n]
        assert ((acts^batch)^~both[other][1]) & ((1<<490)-1)==0
        true_fit=fit(both,acts^batch,mask,[batch])
        assert list(true_fit)==stage['unknown']==stage['known']
        assert list(fit(both,acts^batch,mask,[]))==stage['flat']
        assert (other not in true_fit)==stage['retracted']
        assert list(fit(both,acts^batch,mask,[batch,new]))==stage['merged_new']
    assert counts=={(z['added'],z['kind'],tuple(z['aware']),tuple(z['flat'])):z['count']
                    for z in rec['histories']}
    missing=rec['false_separation']
    assert list(fit(both,acts^new,mask,[batch]))==missing['claimed_distinct']==[other]
    assert list(fit(both,acts^new,mask,[batch,new]))==missing['shared']==[T,X]
    for j in (490,491):
        assert fit(both,acts^batch,mask^(1<<j),[batch])==(T,X)
assert set(fits)=={(),(T,),(X,),(T,X)}
assert set(r['transfer']['stopping'])=={'95','100'}

# Test every nonempty flip set compatible with one intake or one format.
fs=supports(mixed,True)
flips={i for i in range(1,64) if any(i & ~z==0 for z in fs)}
assert flips=={bits(row) for row in f['flip_sets']}
for design in (simple,mixed):
    code=encode(base+[G[486+i] for i in design])
    groups=[g<<486 for g in supports(design,True)]
    if design==simple:
        all_c=~code[T][1] & ((1<<486)-1)
        assert fit(code,all_c,mask,groups)==(T,X)
    else:
        for t,flip in product((T,X),flips):
            assert fit(code,~code[t][1]^(flip<<486),mask,groups)==(t,)

# Recompute the complete later-action judgments from the two costs.
cases=Counter()
for b,c in product(combinations(range(5),2),range(5)):
    for terms in product((1,2,4),(1,2,4),(0,1,3),(0,1,3)):
        for wait in [(0,2),(2,0)]:
            values=[gap(b,c,terms+wait,t) for t in (T,X)]
            for action in (-1,1):
                cases[tuple('challenge' if v*action<0 else 'accept' for v in values)]+=1
assert sum(cases.values())==16200
for record in r['transfer']['by_fit']:
    counts=Counter()
    for actual,n in cases.items():
        possible={actual[int(i==X)] for i in record['fit']}
        output='conflict' if not possible else 'withhold' if len(possible)>1 else next(iter(possible))
        counts[actual[int(record['truth']==X)]+'_'+output]+=n
    assert counts==record['counts']
for t in (T,X):
    stops=Counter()
    for actual,n in cases.items():
        for j,stage in enumerate(r['trials'][str(t)]['path']):
            if len({actual[int(i==X)] for i in stage['unknown']})==1:
                stops[str(j)]+=n
                break
    assert stops==r['transfer']['stopping'][str(t)]
print('Verified 15 source partitions, both minimum repairs and 504 histories per teacher.')
print('Verified 16,200 later proposals, stopping decisions, format collision and',len(flips),'flip sets.')
