"""Outcome enumeration and separate checks of labels, minimality and transfer."""
from itertools import product, combinations
from pathlib import Path
from fractions import Fraction
from collections import Counter, defaultdict
import json

if not __debug__:
    raise SystemExit("Assertions required")
saved = json.loads(Path("results.json").read_bytes())
boundary = json.loads(Path("boundary.json").read_bytes())
hyp = [tuple(h) for h in saved['hypotheses']]
assert len(hyp)==100 and set(hyp)==set(product(('marginal','repeat','any','conditional'),range(5),range(5)))


def worlds(pair,c):
    # A has passed, so failures are possible only at the three remaining roots.
    result = Counter()
    for bits in product(range(4),repeat=3):
        fails = {j+2 for j,n in enumerate(bits) if n==0}
        b = bool(fails.intersection(pair))
        z = c in fails
        assert (not b and not z)==(not z and not b)
        result[b,z]+=1
    return result


def costs(dist,b,c):
    bc = cb = 0
    for (first,second),mass in dist.items():
        bc += mass * (b if first else b+c)
        cb += mass * (c if second else c+b)
    return bc,cb


def perceived(kind,pair,c):
    if kind=='conditional':
        return worlds(pair,c)
    # Each unrecognized source is treated as a new independent draw.
    b = (2,3)
    if (kind=='repeat' and pair==(0,1)) or (kind=='any' and min(pair)<2):
        b = (0,1)
    return worlds(b,0 if kind=='any' and c<2 else 4)


def pick(dist,b,c):
    bc,cb = costs(dist,b,c)
    return int(cb<bc)


# Rebuild all labels, candidates and counterfactual demonstrations.
errors = [set() for _ in hyp]
questions = {}
for mode, name in enumerate(('ordinary_labels','free_labels')):
    labels=[]
    for n,pair in enumerate(((2,3),(0,2),(0,1))):
        actual = worlds(pair,4)
        assumed = {kind:perceived(kind,pair,4) for kind in {h[0] for h in hyp}}
        for eb,ec,hb,hc in product(range(1,4),range(1,4),range(3),range(3)):
            key=(mode,n,eb,ec,hb,hc)
            y=pick(actual,eb+hb,ec+hc)
            labels.append(y)
            wrong=set()
            for i,(kind,u,v) in enumerate(hyp):
                w = u if mode else u+v
                if pick(assumed[kind],4*eb+w*hb,4*ec+w*hc)!=y:
                    wrong.add(i)
                    errors[i].add(key)
            questions[key]=(y,wrong)
    assert labels==saved[name]
prior = {i for i,s in enumerate(errors) if not any(k[0]==0 for k in s)}
final = {i for i,s in enumerate(errors) if not s}
assert sorted(prior)==saved['ordinary'] and sorted(final)==saved['final']
assert {hyp[i] for i in prior}=={('conditional',i,4-i) for i in range(5)}
assert {hyp[i] for i in final}=={('conditional',4,0)}
for i,j,k in saved['separation']:
    assert (tuple(k) in errors[i]) != (tuple(k) in errors[j])
assert len(saved['separation'])==10


def certify(field, eligible):
    selected = saved[field]['witnesses']
    wrong = set()
    for key, answer in selected:
        actual, rejected = questions[tuple(key)]
        assert actual==answer
        wrong.update(rejected)
    assert eligible-wrong==final
    # All masks retained, including subsets. Exhaust every shorter certificate.
    masks={frozenset(s & eligible) for key,(_,s) in questions.items()
           if field=='combined' or key[0]==1}
    for k in range(len(selected)):
        assert not any(eligible-set().union(*group)==final for group in combinations(masks,k))


certify('combined',set(range(100)))
certify('extra',prior)
live=prior
for step in saved['greedy']:
    _,key=min((max(len(s&live),len(live-s)),k) for k,(_,s) in questions.items() if k[0])
    y,bad=questions[key]
    assert list(key)==step['key'] and step['observed']==y
    assert sorted(live-bad)==step['groups'][y]
    live=live-bad
assert live==final


def classify(options):
    if all(x<=y for x,y in options):
        return 'B'
    if all(x>y for x,y in options):
        return 'C'
    return 'C_tie' if all(x>=y for x,y in options) else 'ask'


controls = [(b,4,0) for b in ('marginal','repeat','any','conditional')]+[('conditional',0,4)]
stats = defaultdict(Counter)
partial = defaultdict(list)
out = Counter()
stage = Counter()
ties = 0
for pair,c in product(combinations(range(5),2),range(5)):
    dist = worlds(pair,c)
    sims = [perceived(h[0],pair,c) for h in controls]
    for eb,ec,hb,hc in product((1,2,4),(1,2,4),(0,1,3),(0,1,3)):
        for tb,tc in ((0,2),(2,0)):
            actual=costs(dist,eb+hb,ec+hc)
            ties+=actual[0]==actual[1]
            for known in pair:
                partial[known,c,eb,ec,hb,hc,tb,tc].append(actual)
            for h,sim in zip(controls,sims):
                _,u,v=h
                action=pick(sim,4*eb+u*hb+v*tb,4*ec+u*hc+v*tc)
                loss=actual[action]-min(actual)
                stats[str(h)]['loss64']+=loss
                name='positive_loss' if loss else 'tie_difference' if action!=(actual[0]>actual[1]) else 'match'
                stats[str(h)][name]+=1
            stage[classify([costs(dist,4*eb+j*hb+(4-j)*tb,4*ec+j*hc+(4-j)*tc)
                            for j in range(5)])]+=1
            action=pick(dist,eb+max(hb,tb),ec+max(hc,tc))
            loss=actual[action]-min(actual)
            out['loss64']+=loss
            out['positive']+=loss>0
            out['tied_difference']+=action!=(actual[0]>actual[1]) and loss==0
s=saved['transfer']
assert s['counts']==dict(complete=8100,objective_ties=ties)
assert stage==s['complete']['ordinary']
assert all(len(v)==4 for v in partial.values()) and len(partial)==s['views']==4050
views=Counter(classify(v) for v in partial.values())
for k,v in views.items():
    assert v==s['partial'][k]
for name,row in stats.items():
    expected=s['controls'][name]
    for k in ('loss64','positive_loss','match','tie_difference'):
        assert row[k]==expected.get(k,0)
    assert Fraction(row['loss64'],64*8100)==Fraction(expected['mean_excess'])
r=boundary['outside_family']
assert all(r[k]==out[k] for k in ('positive','tied_difference'))
assert Fraction(out['loss64'],64*8100)==Fraction(r['mean_excess'])
print('Both menus, 100 rules, minimum certificates and all 10 ordinary survivor pairs agree.')
print('Verified 8100 outcomes by case, 4050 incomplete views, baseline losses and outside rival.')
