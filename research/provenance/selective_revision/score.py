"""Compare both frozen policies against full replay and an independent key."""
import argparse
from collections import Counter
from dataclasses import replace
from functools import cache
import json
from pathlib import Path

from observe import inputs, observe, source
from policy import ALL, PAIRS, SOURCES, WORLDS, run, unpack, values

KEY = json.loads(Path(__file__).with_name('key.json').read_text())
PARTITIONS = KEY['worlds']
NAMES = ('Ring','Lake','Fold','later Ring')
ORDER = {'normal':(3,2,1,0),'reversed':(0,1,2,3)}
ACCESS = {'open':ALL, 'blocked':ALL ^ (1<<PAIRS.index((2,3)))}
FOCUS = '0111'
METHODS = ('recent','coverage')


def name(k):
    i,j = PAIRS[k]
    return SOURCES[i]+'/'+SOURCES[j]


def mask(s):
    return sum(1<<k for k,(i,j) in enumerate(PAIRS) if s[i]==s[j])


MASKS = tuple(map(mask,PARTITIONS))
assert sorted(MASKS)==list(WORLDS) and len(MASKS)==15


class Renamed:
    """Unlogged judge. Replace the source identity after term translation."""
    def __init__(self, reading, partition):
        self.reading = reading
        self.names = dict(zip(SOURCES,partition))

    def decode(self, row):
        term,owner = self.reading.decode(row)
        return term,'new-'+self.names[owner]


def full_replay(archive,packet,reading):
    now,later = inputs(archive,packet)[::3]
    current = source.evaluate(now[0],reading,archive['proposals'])
    geometry = source.evaluate(later[0],reading,{'Ring':archive['proposals']['Ring']})
    return ''.join(current[n].status for n in NAMES[:3])+geometry['Ring'].status


def prepare():
    archive = source.load()
    readings = {r.code()[:-1]:r for r in source.readings(archive) if not r.shared}
    assert len(readings)==4
    records = {}
    for case,row in KEY['status_by_case'].items():
        packet,code = case.split('/')
        reading = readings[code]
        bits,old,calls = observe(archive,packet,reading)
        table = tuple(row[i:i+4] for i in range(0,len(row),4))
        assert old==values(bits,0)==full_replay(archive,packet,reading)
        assert table[PARTITIONS.index('0122')]==full_replay(archive,packet,replace(reading,shared=True))
        for s,expected,m in zip(PARTITIONS,table,MASKS,strict=True):
            assert expected==full_replay(archive,packet,Renamed(reading,s)),(case,s)
            assert values(bits,m)==expected,(case,s)
        records[case]=bits,old,calls,table
    assert len(records)==324
    return records


@cache
def alternatives(known,replies):
    return [i for i,m in enumerate(MASKS) if m&known==replies]


@cache
def exact(table,known,replies):
    rows = alternatives(known,replies)
    groups = [''.join(sorted({table[i][j] for i in rows})) for j in range(4)]
    return ''.join(s if len(s)==1 else '?' for s in groups)


@cache
def path(bits,access,order,method,m):
    allowed = ACCESS[access]
    def ask(k):
        assert allowed>>k&1
        return bool(m>>k&1)
    return list(run(bits,allowed,ORDER[order],method,ask))


def trace(record,world,access,order,method,budget):
    bits,old,_,table = record
    m = mask(world)
    trail = path(bits,access,order,method,m)[:budget+1]
    queries = []
    prior = 0
    for answer,known,same,_ in trail:
        if known:
            k = (known^prior).bit_length()-1
            queries.append([name(k), 'same' if same>>k&1 else 'distinct',answer])
        prior = known
    result,known,same,scores = trail[-1]
    choices = alternatives(known,same)
    reasons = {}
    for j,label in enumerate(NAMES):
        row = unpack(bits,j)
        pairs = [name(k) for k in range(6) if row>>k&1]
        options = {}
        for i in choices:
            options.setdefault(table[i][j],PARTITIONS[i])
        action = 'open' if result[j]=='?' else 'retain' if result[j]==old[j] else 'revise'
        reasons[label] = dict(opposed=bool(row&64),support_pairs=pairs,
                              before=old[j],after=result[j],action=action,
                              one_partition_per_possible_status=options)
    return dict(queries=queries,scores=scores,remaining=len(choices),reasons=reasons)


class Summary:
    def __init__(self):
        self.common = Counter()
        self.counts = {k:Counter() for k in METHODS}
        self.minimum = dict.fromkeys(METHODS,4)

    def add(self,old,truth,inaccessible,points):
        changed = sum(x!=y for x,y in zip(old,truth))
        a,b = (points[k][0] for k in METHODS)
        self.common.update(cases=1,changes=changed,unchanged=4-changed,
                           inaccessible=inaccessible,coverage_wins=int(a.count('?')>b.count('?')),
                           recent_wins=int(a.count('?')<b.count('?')),ties=int(a.count('?')==b.count('?')))
        for k,(out,known,_,scores) in points.items():
            settled = 4-out.count('?')
            self.minimum[k] = min(self.minimum[k],settled)
            unresolved = sum(x=='?' and y!=z for x,y,z in zip(out,old,truth))
            missed = out.count('?')-unresolved
            self.counts[k].update(resolved=settled,open=4-settled,
                                  correct_changes=changed-unresolved,
                                  retained=4-changed-missed,unchanged_left_open=missed,
                                  later_left_open=int(out[3]=='?' and truth[3]==old[3]),
                                  budget_open=4-settled-inaccessible,
                                  errors=sum(x!='?' and x!=y for x,y in zip(out,truth)),
                                  queries=known.bit_count(),branch_scores=scores)

    def report(self):
        result = dict(self.common)
        for k,v in self.counts.items():
            assert v['errors']==0 and v['open']>=result['inaccessible']
            result[k] = dict(v,worst_resolved=self.minimum[k],
                             mean_resolved=round(v['resolved']/result['cases'],5))
        return result


def score(records):
    result = dict(cases=len(records),worlds=PARTITIONS,
                  old_pair_comparisons=sum(r[2] for r in records.values()),
                  unique_caches=len({r[0] for r in records.values()}),
                  controls={},runs={})
    focus_index = PARTITIONS.index(FOCUS)
    result['controls']['harmless_relabels'] = sum(old==table[PARTITIONS.index('0123')]
                                                    for _,old,_,table in records.values())
    result['controls']['shared_loss_multiple'] = sum(
        sum(a!=b for a,b in zip(old,t[focus_index]))>=2 for _,old,_,t in records.values())
    result['controls']['equal_support_disjoint_origins'] = sum(
        any(old[i]==old[3]=='S' and not (unpack(bits,i)&unpack(bits,3)&ALL)
            and not any(unpack(bits,i)>>k&1 and set(PAIRS[k])&{0,1} for k in range(6))
            for i in range(3)) for bits,old,_,_ in records.values())
    assert result['controls']['harmless_relabels']==324
    assert result['controls']['shared_loss_multiple']
    # Geometry uses the count. An available music/weaving-only proof can
    # coincide with it even if another proof uses the count.
    result['controls']['separate_equal_witnesses'] = sum(
        old[2]==old[3]=='S' and bool(unpack(bits,2)>>PAIRS.index((2,3))&1)
        for bits,old,_,_ in records.values())
    assert result['controls']['separate_equal_witnesses']
    for access,allowed in ACCESS.items():
        for order in ORDER:
            aggregate = [Summary() for _ in range(7)]
            focus = Summary()
            for case,(bits,old,_,table) in records.items():
                for i,m in enumerate(MASKS):
                    truth = table[i]
                    limit = exact(table,allowed,m&allowed)
                    runs = {k:path(bits,access,order,k,m) for k in METHODS}
                    for trial in runs.values():
                        assert trial[-1][0]==limit
                        for q,(out,known,same,_) in enumerate(trial):
                            assert known.bit_count()==q and known&~allowed==0
                            assert same==m&known and out==exact(table,known,same)
                    for budget,s in enumerate(aggregate):
                        pts = {k:v[min(budget,len(v)-1)] for k,v in runs.items()}
                        s.add(old,truth,limit.count('?'),pts)
                        if budget==2 and i==focus_index:
                            focus.add(old,truth,limit.count('?'),pts)
            result['runs'][access+'_'+order] = dict(
                budgets=[s.report() for s in aggregate],focus_two=focus.report())
    blocked = result['runs']['blocked_normal']['budgets'][6]
    assert blocked['inaccessible']>0
    assert result['runs']['open_normal']['budgets'][6]['recent']['open']==0
    return result


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument('--case')
    parser.add_argument('--world',choices=PARTITIONS,default=FOCUS)
    parser.add_argument('--access',choices=ACCESS,default='open')
    parser.add_argument('--order',choices=ORDER,default='normal')
    parser.add_argument('--budget',type=int,choices=range(7),default=2)
    args = parser.parse_args()
    records = prepare()
    if args.case:
        report = {k:trace(records[args.case],args.world,args.access,args.order,k,args.budget)
                  for k in METHODS}
    else:
        report = score(records)
    print(json.dumps(report,sort_keys=True,indent=2))
