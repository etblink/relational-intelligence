"""Query selection. No archive, scoring key or true partition is available here."""
from itertools import combinations

SOURCES = ('scan','count','music','weaving')
PAIRS = tuple(combinations(range(4),2))
ALL = (1<<len(PAIRS))-1


def equivalence(mask):
    rows = [1<<i for i in range(4)]
    for k,(i,j) in enumerate(PAIRS):
        if mask>>k&1:
            rows[i] |= 1<<j
            rows[j] |= 1<<i
    return all(rows[i]==rows[j] for i,j in PAIRS if rows[i]>>j&1)


WORLDS = tuple(m for m in range(ALL+1) if equivalence(m))


def unpack(cache, j):
    return (cache >> (7*j)) & 127


def values(cache, same):
    result = ''
    for j in range(4):
        row = unpack(cache,j)
        result += "GSOC"[2*(row>>6)+bool(row & ALL & ~same)]
    return result


def definite(possible, table):
    return ''.join(a[0] if len(set(a))==1 else '?'
                   for a in zip(*(table[m] for m in possible)))


def run(cache, allowed, newest, method, ask):
    """Yield a checkpoint before each query, including the final checkpoint.

    Both methods keep the same 28-bit cache and known/answer bit masks.
    The possible worlds and scores are transient computations.
    """
    assert method in ('recent','coverage')
    known = same = scores = 0
    table = {m:values(cache,m) for m in WORLDS}
    while True:
        possible = [m for m in WORLDS if m & known == same]
        assert possible
        verdict = definite(possible,table)
        yield verdict, known, same, scores
        if '?' not in verdict:
            break
        available = [k for k in range(6) if allowed>>k&1
                     and len({m>>k&1 for m in possible})==2]
        if not available:
            break
        # Prefer a still-variable comparison actually made for the newest
        # unresolved claim. Other edges can help by transitivity if blocked.
        def priority(k):
            return next((rank for rank,j in enumerate(newest)
                         if verdict[j]=='?' and unpack(cache,j)>>k&1),4),k
        available.sort(key=priority)
        k = available[0]
        if method=='coverage':
            best = (-1,-1)
            for candidate in available:
                settled = [4-definite([m for m in possible if m>>candidate&1==bit],
                                      table).count('?') for bit in (0,1)]
                scores += 2
                score = (min(settled),sum(settled))
                if score>best:
                    k,best = candidate,score
        reply = ask(k)
        if type(reply) is not bool:
            raise ValueError("Expected a Boolean comparison")
        known |= 1<<k
        same |= int(reply)<<k
