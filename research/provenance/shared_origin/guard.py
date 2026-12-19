"""Quick regression for the current RI-WD-05 cubic table under the RI-WD-04 contract."""
from hashlib import sha256
import json
import sys

from check import OLD, PINS, oracle

sys.path.insert(0,str(OLD))
import audit
import distance


def compare(points, planted):
    name = '../evidence_adequacy/receipt.json'
    data = (OLD/name).read_bytes()
    if sha256(data).hexdigest()!=PINS[name]:
        raise ValueError("RI-WD-04 receipt changed. Check the reference before reuse.")
    old = json.loads(data)['cubic_omission']
    z = tuple(old['counterexample'])
    reference = oracle()
    if set(points)!=reference.keys() or len(points)!=len(reference):
        raise ValueError("Observation menu changed")
    if planted(z)['cubic']!=old['veto_value']:
        raise ValueError(f"RI-WD-04 witness failed at {z}")
    changed = [x for x in points if (planted(x)['cubic']!=0)!=reference[x]]
    if changed:
        raise ValueError(f"Cubic labels changed at {len(changed)} points, first at {changed[0]}")
    return len(reference)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    count = compare(audit.points,audit.planted)
    shared = distance.planted is audit.planted
    if not shared:
        compare(distance.points,distance.planted)
    print(f"{count} cubic labels and the earlier witness match. Shared generator: {shared}.")
