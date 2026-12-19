"""Public-domain enumeration and conditional messages. No realized history cache."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product


def direction(i,j=None,sign=0):
    return tuple(int(k==i)+sign*int(k==j) for k in range(3))


DIRECTIONS = tuple(direction(i) for i in range(3))+tuple(
    direction(i,j,h) for i,j in combinations(range(3),2) for h in (1,-1))
DOMAIN = tuple(product((-1,0,1),repeat=3))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def step(w,u,goal,keep=None):
    z = u
    if keep is not None:
        scale = F(dot(u,keep),dot(keep,keep))
        z = tuple(x-scale*y for x,y in zip(u,keep))
    error = goal-dot(w,u)
    if not error:
        return w
    if not any(z):
        raise ValueError('conflicting requirements')
    gain = F(error,dot(z,z))
    return tuple(a+gain*b for a,b in zip(w,z))


def encode(states,target,value,bits):
    labels = sorted({target(item) for item in states})
    if len(labels)>2**bits:
        raise ValueError('over budget')
    return labels.index(value)


def select(states,target,message):
    labels = sorted({target(item) for item in states})
    if not 0<=message<len(labels):
        raise ValueError('invalid message')
    return [item for item in states if target(item)==labels[message]]


def unique(values):
    options = set(values)
    if not options:
        raise ValueError('empty history class')
    return next(iter(options)) if len(options)==1 else None


def first_book(r):
    classes = defaultdict(list)
    for origin in DOMAIN:
        classes[step(origin,r,0)].append(origin)
    return classes


def second_book(r,s,b):
    classes = defaultdict(list)
    for origin in DOMAIN:
        before = step(origin,r,0)
        current = step(before,s,b,r)
        alone = step(origin,s,b)
        classes[current].append((before,alone))
    return classes


def identity(x):
    return x


KEY = dict(none=lambda pair:(), latest=lambda pair:pair[0],
           selective=lambda pair:pair[1], either=identity)
BUDGET = dict(none=0,latest=3,selective=3,either=4)


def first(w,r,book,method):
    row = step(w,r,0)
    msg = 0 if method=='none' else encode(book[row],identity,w,BUDGET[method])
    return row,msg


def second(state,r,s,b,book1,book2,method):
    # The second constraint arrives only after the first transition.
    before,code = state
    current = step(before,s,b,r)
    if method=='none':
        return current,0
    if method=='latest':
        target = before
    else:
        origin = unique(select(book1[before],identity,code))
        later = step(origin,s,b)
        target = later if method=='selective' else (before,later)
    return current,encode(book2[current],KEY[method],target,BUDGET[method])


def read(state,book,method):
    # Outputs for withdraw first, withdraw second, withdraw neither.
    current,code = state
    compatible = select(book[current],KEY[method],code)
    return unique(b for a,b in compatible), unique(a for a,b in compatible), current


def packed_labels(states):
    """Spend up to eight labels while keeping the latest predecessor exact."""
    pairs = sorted(set(states))
    if len(pairs)>9:
        raise ValueError('outside design')
    labels = {pair:i for i,pair in enumerate(pairs)}
    if len(pairs)==9:
        collision = next(i for i in range(1,9) if pairs[i-1][0]==pairs[i][0])
        for i in range(collision,9):
            labels[pairs[i]]=i-1
    return labels


def packed_second(state,r,s,b,book1,book2):
    before,code = state
    current = step(before,s,b,r)
    origin = unique(select(book1[before],identity,code))
    label = packed_labels(book2[current])[before,step(origin,s,b)]
    return current,label


def packed_read(state,book):
    current,msg = state
    compatible = [pair for pair,i in packed_labels(book[current]).items() if i==msg]
    return unique(b for a,b in compatible), unique(a for a,b in compatible)
