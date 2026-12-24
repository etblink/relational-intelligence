"""RI-ME-02. Exact comparisons. Weights in quarters, risks in sixteenths."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json

BELIEFS = ('marginal', 'repeat', 'any', 'conditional')
H = list(product(BELIEFS, range(5), range(5)))
T = ('conditional', 4, 0)
R = ('conditional', 0, 4)
ROOTS = tuple(range(5))
PAIRS = list(combinations(ROOTS, 2))
A = {0, 1}
RISK = (0, 4, 7)
TRAIN = ((2, 3), (0, 2), (0, 1))


def document(pair, c, rename=False):
    # All five fields have distinct record IDs, even when roots coincide.
    roots = ['source-' + str(i) for i in ((3, 0, 4, 2, 1) if rename else ROOTS)]
    fields, records = {}, {}
    for n, (field, index) in enumerate(zip(('a','b','x','y','z'), (0,1,*pair,c), strict=True)):
        ref = ('copy-' + str(9-n)) if rename else ('record-' + str(n))
        fields[field] = ref
        if index is not None:
            records[ref] = roots[index]
    if rename:
        fields['x'], fields['y'] = fields['y'], fields['x']
    return dict(fields=fields, records=records, catalog=sorted(roots),
                note='unrelated edit' if rename else 'review')


def resolve(doc):
    def root(f):
        return doc['records'].get(doc['fields'][f])
    done = {root('a'),root('b')}
    left = {root('x'),root('y')} - {None}
    right = {root('z')}
    possible = [left] if len(left)==2 else [left | {x} for x in doc['catalog'] if x not in left]
    return [(done,b,right) for b in possible]


def risks(triple, belief):
    done, b, c = triple
    def pending(s):
        if belief == 'conditional':
            return s - done
        if (belief == 'repeat' and s == done) or (belief == 'any' and s & done):
            return set()
        return s
    return RISK[len(pending(b))], RISK[len(pending(c))]


def difference(risks16, terms, weights):
    # 64 times (expected cost C-first minus expected cost B-first).
    eb, ec, hb, hc, tb, tc = terms
    u, v = weights
    pb, pc = risks16
    return pb*(4*ec + u*hc + v*tc) - pc*(4*eb + u*hb + v*tb)


def gap(triple, terms, h):
    return difference(risks(triple,h[0]), terms, h[1:])


def true_gap(pair, c, terms):
    # Generate labels directly from the latent case without the report resolver.
    eb, ec, hb, hc, _, _ = terms
    bpass = 3**len(set(pair)-A) * 4**len(set(pair)&A)
    cpass = 16 if c in A else 12
    b_first = 16*(eb+hb) + bpass*(ec+hc)
    c_first = 16*(ec+hc) + cpass*(eb+hb)
    return 4*(c_first-b_first)


def observations():
    rows = []
    for mode, n, eb, ec, hb, hc in product((0,1), range(3), range(1,4), range(1,4), range(3), range(3)):
        terms = (eb,ec,hb,hc,0 if mode else hb,0 if mode else hc)
        p = TRAIN[n]
        triple, = resolve(document(p,4))
        renamed, = resolve(document(p,4,True))
        for belief in BELIEFS:
            assert risks(triple,belief) == risks(renamed,belief)
        # 0 = B first, 1 = C first
        answer = int(true_gap(p,4,terms)<0)
        choices = [int(gap(triple,terms,h)<0) for h in H]
        assert choices[H.index(T)] == answer
        rows.append(((mode,n,eb,ec,hb,hc), choices, answer))
    return rows


def fit(rows, start):
    return [i for i in start if all(pred[i]==y for _,pred,y in rows)]


def certificate(rows, start, final):
    # Each observed choice rules out a subset of the false hypotheses.
    target = sum(1 << i for i in set(start)-set(final))
    examples = {}
    for key,pred,y in rows:
        mask = sum(1 << i for i in start if pred[i]!=y)
        if mask:
            examples.setdefault(mask, (key,y))
    # With uniform question cost a proper subset is never needed.
    masks = [m for m in examples if not any(m!=s and (m | s)==s for s in examples)]
    tested = []
    for size in range(len(masks)+1):
        tested.append(0)
        for group in combinations(masks,size):
            tested[-1] += 1
            covered = 0
            for m in group:
                covered |= m
            if covered == target:
                return dict(distinct=len(examples), maximal=len(masks), tested=tested,
                            witnesses=[examples[m] for m in group])
    raise AssertionError('No certificate')


def identify():
    rows = observations()
    plain, free = rows[:243],rows[243:]
    ids = list(range(len(H)))
    old = fit(plain,ids)
    final = fit(free,old)
    live = old.copy()
    trace = []
    while len(live)>1:
        def imbalance(row):
            return abs(2*sum(row[1][i] for i in live)-len(live))
        key,pred,y = min(free,key=imbalance)
        if len({pred[i] for i in live})==1:
            break
        split = [[i for i in live if pred[i]==j] for j in (0,1)]
        live = split[y]
        trace.append(dict(key=key, groups=split, observed=y))
    assert live==final
    # First possible differing demonstration for each pair of ordinary survivors.
    separation = []
    for i,j in combinations(old,2):
        witness = next((key for key,pred,_ in free if pred[i]!=pred[j]),None)
        separation.append([i,j,witness])
    return dict(verdict_only=len(ids), hypotheses=H, ordinary=old, final=final,
                separation=separation, greedy=trace, ordinary_labels=[y for _,_,y in plain],
                free_labels=[y for _,_,y in free], extra=certificate(free,old,final),
                combined=certificate(rows,ids,final))


def test_terms():
    for eb,ec,hb,hc in product((1,2,4),(1,2,4),(0,1,3),(0,1,3)):
        for tb,tc in ((0,2),(2,0)):
            yield eb,ec,hb,hc,tb,tc


def classify(values):
    # The preferred tie convention is B. A tie also makes C cost-safe.
    if min(values)>=0:
        return 'B'
    if max(values)<0:
        return 'C'
    return 'ask' if max(values)>0 else 'C_tie'


def transfer(record):
    stages = {'ordinary': record['ordinary'], 'final': record['final']}
    controls = [(b,4,0) for b in BELIEFS] + [R]
    tallies = {str(h):Counter() for h in controls}
    examples = {}
    status = {key:Counter() for key in stages}
    seen = Counter()
    errors = {str(h):Counter() for h in controls}
    worlds = {}
    for pair,c in product(PAIRS,ROOTS):
        actual, = resolve(document(pair,c))
        renamed, = resolve(document(pair,c,True))
        for b in BELIEFS:
            assert risks(actual,b)==risks(renamed,b)
        for terms in test_terms():
            g = true_gap(pair,c,terms)
            worlds[pair,c,terms] = g
            assert g == gap(actual,terms,T)
            seen['complete'] += 1
            seen['objective_ties'] += g==0
            for stage, ids in stages.items():
                ds = [gap(actual,terms,H[i]) for i in ids]
                kind = classify(ds)
                status[stage][kind]+=1
                if kind!='ask':
                    assert (g>=0 if kind=='B' else g<=0)
            for h in controls:
                wrong = (gap(actual,terms,h)<0)!=(g<0)
                s = str(h)
                cat = 'positive_loss' if wrong and g else 'tie_difference' if wrong else 'match'
                tallies[s][cat]+=1
                if wrong and g:
                    errors[s][len(set(pair)&A)]+=1
                    tallies[s]['loss64'] += abs(g)
                    if abs(g)>examples.get(s,{}).get('loss64',0):
                        examples[s] = dict(pair=pair,c=c,terms=terms,teacher='C' if g<0 else 'B',loss64=abs(g))
    for k,v in tallies.items():
        v['mean_excess'] = str(Fraction(v['loss64'],64*seen['complete']))
    # Remove either B field, discarding slot ordering. Key by remaining root, C and prices.
    views = {}
    for (pair,c,t),g in worlds.items():
        for x,y in (pair,pair[::-1]):
            views.setdefault((x,c,t),{})[y]=g
    losses = Counter()
    receipts = {}
    for (x,c,t), latent in views.items():
        assert len(latent)==4
        possible = resolve(document((x,None),c))
        ds = [gap(a,t,H[i]) for a in possible for i in record['final']]
        assert sorted(ds)==sorted(gap(a,t,H[i]) for a in resolve(document((x,None),c,True))
                                  for i in record['final'])
        choice = classify(ds)
        losses[choice]+=1
        if choice!='ask':
            assert all((v>=0 if choice=='B' else v<=0) for v in latent.values())
        elif len(record['final'])==1:
            assert min(latent.values())<0<max(latent.values())
        receipts.setdefault(choice,dict(x=x,c=c,terms=t,truth64=latent))
        for y,g in latent.items():
            restored, = resolve(document((x,y),c))
            assert gap(restored,t,T)==g
            resolved = classify([gap(restored,t,H[i]) for i in record['final']])
            losses['after_restoration_ambiguous']+=resolved=='ask'
            losses['after_restoration_total']+=1
    return dict(counts=seen, complete=status, controls=tallies, witnesses=examples,
                errors_by_B_overlap=errors, views=len(views), partial=losses,partial_examples=receipts)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    result = identify()
    result['transfer'] = transfer(result)
    print(json.dumps(result,indent=2))
