"""Score the frozen learner on the existing Aster evaluator, one setting per line."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys

from audit import assess, need
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'archive_revision'))
import prototype as source


def main():
    archive = source.load()
    readings = source.readings(archive)
    need(len(readings)==8,'readings')
    proposals = archive['proposals']
    names = [(name,side) for name in proposals for side in ('support','opposition')]
    totals = Counter()
    for signs,reading,version in product(product('+-',repeat=4),readings,('now','replace_scan')):
        packet = ''.join(signs)
        rows = source.snapshot(archive,packet,version)
        ids = sorted(rows)
        need(len(ids)==6,'snapshot')
        def proofs(x):
            kept = {key:rows[key] for j,key in enumerate(ids) if x & (1<<j)}
            result = source.evaluate(kept,reading,proposals)
            return [getattr(result[name],side) for name,side in names]
        def ask(x):
            return tuple(map(bool,proofs(x)))
        record = assess(len(ids),len(names),ask)
        direct = [sorted(sum(1<<ids.index(key) for key in group) for group in routes)
                  for routes in proofs(63)]
        need(record['supports']==direct,'support mismatch')
        totals['settings']+=1
        totals['outputs']+=len(names)
        totals['minimal_sets']+=sum(map(len,direct))
        totals['multiple_routes']+=sum(len(r)>1 for r in direct)
        totals['without_route']+=sum(not r for r in direct)
        totals['mandatory_queries']+=len(record['boundary'])
        totals['union_wrong']+=record['union_wrong']
        totals['initial_unresolved']+=record['single_unseen']['unresolved']
        totals['common_labels']+=len(names)*record['all_common_masks']
        for method in ('fixed','adaptive','low'):
            stats = record[method]
            totals[method+'_queries']+=len(stats['trace'])
            totals[method+'_budget']+=stats['budget']
            totals[method+'_forced']+=stats['all_common']['correct']
            totals[method+'_unresolved']+=stats['all_common']['unresolved']
        record.update(packet=packet,version=version,reading=reading.code(),inputs=ids)
        print(json.dumps(record,separators=(',',':')))
    need(totals['settings']==256,'grid')
    print(json.dumps(dict(names=names,totals=totals),indent=2),file=sys.stderr)


if __name__=='__main__':
    main()
