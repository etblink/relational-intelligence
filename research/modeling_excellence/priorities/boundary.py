"""Intersect all conditional-choice constraints. Exact interval endpoints."""
import json
from itertools import product, combinations
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise SystemExit('Assertions required')
r = json.loads(Path('results.json').read_bytes())


def interval(labels, start, stop):
    low, high = F(start), F(stop)
    lc = hc = True
    examples = []
    for key, y in zip(product(range(3),range(1,4),range(1,4),range(3),range(3)),labels,strict=True):
        n, eb, ec, hb, hcst = key
        p = (7,4,0)[n]
        # B if p*(ec + s*hcst) - 4*(eb + s*hb) >= 0.
        a = p*ec-4*eb
        b = p*hcst-4*hb
        if not b:
            assert (a<0) == y
            continue
        edge = F(-a,b)
        closed = not y
        lower = (b>0)==closed
        if lower and edge>=low:
            lc = closed and (edge!=low or lc)
            low = edge
        if not lower and edge<=high:
            hc = closed and (edge!=high or hc)
            high = edge
        examples.append((key,edge,lower,closed))
    assert low<high or (low==high and lc and hc)
    return dict(low=str(low), high=str(high), include_low=lc, include_high=hc,
                binding=[(key,'lower' if side else 'upper',closed)
                         for key,e,side,closed in examples if e==(low if side else high)])


s = interval(r['ordinary_labels'],0,2)
u = interval(r['free_labels'],0,1)
assert s['low']==s['high']==u['low']==u['high']=='1'

# The selected one-example certificate was C on B=(1,1) versus C=(1,0)
# with B entirely new. It only says 7 < 4(1+u).
sample = r['extra']['witnesses']
assert sample==[[[1,0,1,1,1,0],1]]
grid = {d:[str(F(k,d)) for k in range(d+1) if 7*d < 4*(d+k)]
        for d in [4,16,100]}
# Counterexample outside the additive family. max(h,t)=h on both training menus.
wrong = ties = total = loss = 0
example = None
for pair,c in product(combinations(range(5),2),range(5)):
    pb = (7,4,0)[len(set(pair)&{0,1})]
    pc = 4 if c>=2 else 0
    for eb,ec,hb,hc in product((1,2,4),(1,2,4),(0,1,3),(0,1,3)):
        for tb,tc in ((0,2),(2,0)):
            total += 1
            real = pb*(ec+hc)-pc*(eb+hb)
            other = pb*(ec+max(hc,tc))-pc*(eb+max(hb,tb))
            if (real<0)!=(other<0):
                wrong += real!=0
                ties += real==0
                loss += abs(real)
                if real and not example:
                    example=dict(pair=pair,c=c,terms=[eb,ec,hb,hc,tb,tc],
                                 actual_gap16=real,rival_gap16=other)
print(json.dumps(dict(ordinary_sum=s,no_wait_burden=u,
      one_example_allowed=grid,outside_family=dict(total=total,
      positive=wrong,tied_difference=ties,mean_excess=str(F(loss,16*total)),example=example)),
      indent=2))
