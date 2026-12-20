"""Post-primary tests. Protect the later decision, check a disjoint pair and an access limit."""
from collections import Counter
import json

from policy import ALL, PAIRS, WORLDS, definite, run, values
from observe import Logged, source
from score import (ACCESS, FOCUS, MASKS, METHODS, PARTITIONS, Renamed,
                   exact, mask, path, prepare, trace)


def guarded(bits, access, actual):
    allowed = ACCESS[access]
    # Consume the newest-first policy's first question. The first two
    # checkpoints contain the initial verdict and the result after one call.
    recent = run(bits,allowed,(3,2,1,0),'recent',lambda k:bool(actual>>k&1))
    next(recent)
    first,known,same,_ = next(recent)
    assert known==1 and first[-1]!='?'
    if '?' not in first:
        return first,known,same,0
    table = {m:values(bits,m) for m in WORLDS}
    possible = [m for m in WORLDS if m&known==same]
    choices = []
    for k in range(6):
        if not (allowed>>k&1):
            continue
        branches = [[m for m in possible if (m>>k&1)==b] for b in (0,1)]
        if not all(branches):
            continue
        scores = [4-definite(branch,table).count('?') for branch in branches]
        age = next((r for r,j in enumerate((3,2,1,0))
                    if first[j]=='?' and (bits>>(7*j+k))&1),4)
        choices.append((min(scores),sum(scores),-age,-k))
    chosen = -max(choices)[3]
    known |= 1<<chosen
    same = actual&known
    return definite([m for m in possible if m&known==same],table),known,same,2*len(choices)


def compare(records,access):
    out = {}
    for title in ('all','focus'):
        totals = Counter()
        for bits,old,_,table in records.values():
            for i,m in enumerate(MASKS):
                if title=='focus' and PARTITIONS[i]!=FOCUS:
                    continue
                v,known,same,work = guarded(bits,access,m)
                assert known.bit_count()<=2 and v==exact(table,known,same)
                assert v[3]==table[i][3]
                totals.update(cases=1,resolved=4-v.count('?'),
                              changed=sum(a!='?' and a!=b for a,b in zip(v,old)),
                              later_open=int(v[3]=='?'),queries=known.bit_count(),
                              branch_scores=work)
                for k in METHODS:
                    history = path(bits,access,'normal',k,m)
                    prev = history[min(2,len(history)-1)][0]
                    totals[k+'_identical'] += int(prev==v)
                    totals[k+'_more_resolved'] += int(prev.count('?')<v.count('?'))
                    totals[k+'_fewer_resolved'] += int(prev.count('?')>v.count('?'))
        out[title] = dict(totals)
    return out


def disjoint():
    a = source.load()
    reading = next(r for r in source.readings(a) if r.code()=='REEM0')
    tasks = [(source.snapshot(a,'.+.+','withdraw_count'),'Fold'),
             (source.snapshot(a,'....','replace_scan'),'Ring')]
    bits = 0
    for j,(rows,label) in enumerate(tasks):
        w = Logged(reading)
        result = source.evaluate(rows,w,{label:a['proposals'][label]})[label]
        assert result.status=='S' and len(w.log)==1
        bits |= 1 << (7*j+PAIRS.index(w.log[0]))
    assert bits==(1<<5)|(1<<7)
    checked = {}
    for s,m in zip(PARTITIONS,MASKS):
        actual = ''.join(source.evaluate(rows,Renamed(reading,s),a['proposals'])[label].status
                         for rows,label in tasks)
        expected = ('S' if s[2]!=s[3] else 'G')+('S' if s[0]!=s[1] else 'G')
        assert actual==expected==values(bits,m)[:2]
        for k in METHODS:
            # Other two slots are empty and fixed. Only slots 0,1 scored.
            steps = list(run(bits,ALL,(1,0,2,3),k,lambda j:bool(m>>j&1)))
            assert steps[-1][0][:2]==expected and len(steps)<=3
        checked[s] = actual
    assert checked['0123']=='SS' and checked['0122']=='GS'
    return checked


def verify():
    records = prepare()
    case = '++++/EREM'
    item = records[case]
    examples = {}
    for k in METHODS:
        examples[k] = trace(item,FOCUS,'open','normal',k,2)
        x,y = [path(item[0],'blocked','normal',k,mask(w)) for w in ('0122','0123')]
        assert x==y and x[-1][0]=='C?SS'
    hidden = trace(item,'0122','blocked','normal','coverage',6)
    assert hidden['reasons']['Lake']['one_partition_per_possible_status']=={'C':'0123','O':'0122'}
    return dict(case=case, focal_traces=examples, blocked_twins=hidden,
                disjoint=disjoint(),guarded={a:compare(records,a) for a in ACCESS})


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(verify(),indent=2,sort_keys=True))
