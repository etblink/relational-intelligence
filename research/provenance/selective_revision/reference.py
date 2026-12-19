"""Independent answer key. Uses the frozen archive facts, no evaluator imports."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


def groups(prefix="0"):
    if len(prefix)==4:
        yield prefix
    else:
        for i in range(int(max(prefix))+2):
            yield from groups(prefix+str(i))


def expected(packet, music, weaving, sources):
    # The original names map to R=return, E=even, M=mirror.
    yes = {'R':set(), 'E':{sources[1]}, 'M':set()}
    no = {'R'}  # the old scan remains adverse at the now snapshot
    for role,sign,owner in zip(music+weaving, packet, sources[2]*2+sources[3]*2):
        if sign=='+':
            yes[role].add(owner)
        elif sign=='-':
            no.add(role)
    result = []
    for u,v in ('RE','RM','EM'):
        supported = bool(yes[u] and yes[v] and len(yes[u]|yes[v])>=2)
        opposed = u in no or v in no
        result.append(('C' if supported else 'O') if opposed else ('S' if supported else 'G'))
    # The later geometry-only branch has just the count and the corrected scan.
    return ''.join(result)+('S' if sources[0]!=sources[1] else 'G')


def frozen():
    data = Path(__file__).resolve().parents[2]/'archive_revision'/'archive.json'
    assert sha256(data.read_bytes()).hexdigest()=='48ad5d64ad9f2f9ea855aa36873bcd93c4faf4fab95a914aa7847c346f958591'
    keys = {}
    for signs,m,w in product(product('.+-',repeat=4),('RE','ER'),('EM','ME')):
        packet = ''.join(signs)
        keys[packet+'/'+m+w] = ''.join(expected(packet,m,w,s) for s in groups())
    assert len(keys)==324 and all(len(row)==60 for row in keys.values())
    return dict(worlds=list(groups()),status_by_case=keys)


if __name__=='__main__':
    print(json.dumps(frozen(),sort_keys=True,indent=2))
