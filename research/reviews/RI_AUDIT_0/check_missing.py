"""Finite check of the conditional missing-data distinction in F01."""
from itertools import product
from collections import Counter
opts=(None,False,True)
for width in (1,2,3):
    words=list(product(opts,repeat=width))
    counts=Counter()
    for a,b in product(words,repeat=2):
        disagree=any(x is not None and y is not None and x!=y for x,y in zip(a,b))
        agree=all(x is not None and x==y for x,y in zip(a,b))
        if agree and disagree:
            raise ValueError('contradiction')
        label='separated' if disagree else 'agree' if agree else 'unresolved'
        counts[label]+=1
        counts['naive extra separations']+=int(a!=b and not disagree)
    if counts['naive extra separations']!=7**width-3**width:
        raise ValueError('count mismatch')
    print(width,dict(counts))
