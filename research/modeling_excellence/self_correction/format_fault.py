"""Post hoc test of overlapping reporting causes (SCOPE.md)."""
from itertools import combinations, product
import json
import sys
sys.dont_write_bytecode = True
import study as s


def causes(rows):
    # Local indices 0..3 are one intake. Each later index is a separate intake.
    intake = [set(range(4))]+[{j} for j in range(4,len(rows))]
    formats = {}
    for j,(key,_) in enumerate(rows):
        formats.setdefault(key[-2:],set()).add(j)
    return intake+list(formats.values())


def safe(rows):
    sets=causes(rows)
    for (a,b),old in s.OLD.items():
        if old>=3:
            continue
        opp={j for j,r in enumerate(rows) if s.opposed(r,a,b)}
        # Each archival opposition consumes one of the two possible causes.
        if any(opp<=set().union(*chosen)
               for chosen in combinations(sets,2-old)):
            return False
    return True


def merged_menu():
    pool=s.POOL.copy()
    for i,(key,_) in enumerate(s.MENU[:243]):
        n,eb,ec,hb,hc,_,_=key
        terms=(eb,ec,hb,hc,2,3)
        pool[486+i]=((n,*terms),s.p.gaps(s.p.m.TRAIN[n],4,terms))
    return pool


def compatible(signed,flags):
    # A violation in the archive permits none in a diagnostic record.
    keep=[]
    for j,js in enumerate(signed):
        old={k for k in js if k<486}
        extra={k-486 for k in js if k>=486}
        if (len(old)==1 and not extra) or (not old and any(extra<=z for z in flags)):
            keep.append(j)
    return keep


def main():
    if not __debug__:
        raise SystemExit('Assertions required')
    q=s.design()['chosen']
    original=s.BATCH+[s.POOL[i] for i in q]
    assert not safe(original)
    # T on format (1,3), X on format (3,1). Both fit every original row.
    collision=s.labels(s.ARCHIVE,s.p.T)+[s.labels([r],s.p.T if r[0][-2:]==(1,3)
                                        else s.p.X)[0] for r in original]
    live=compatible(s.defects(s.ARCHIVE+original,collision),causes(original))
    assert set(s.p.TEACHERS)<=set(live)
    pool=merged_menu()
    # One intake for the first four records. A two-addition repair must
    # separate T from X on BOTH new rows to achieve three distinct intakes.
    useful=[i for i,r in pool.items() if s.opposed(r,s.p.T,s.p.X)]
    best=next((jj for jj in combinations(useful,2)
               if safe(s.BATCH+[pool[i] for i in jj])),None)
    assert best is not None, 'Two-row repair not found. Extend the search.'
    rows=s.BATCH+[pool[i] for i in best]
    flags=causes(rows)
    flips=sorted({items for z in flags for n in range(1,len(z)+1)
                  for items in combinations(sorted(z),n)})
    for a in s.p.TEACHERS:
        for change in flips:
            acts=s.labels(s.ARCHIVE+rows,a)
            for j in change:
                acts[486+j]*=-1
            assert compatible(s.defects(s.ARCHIVE+rows,acts),flags)==[a]
    result=dict(original_collision=dict(answers=collision[486:],fits=live),
                selected=best,questions=[dict(key=pool[i][0],T64=pool[i][1][s.p.T],
                    X64=pool[i][1][s.p.X]) for i in best],causes=list(map(sorted,flags)),
                distinct_flips_per_teacher=len(flips),flip_sets=flips)
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
