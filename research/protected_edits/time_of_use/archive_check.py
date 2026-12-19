"""Use the existing Aster archive and R2 interface without editing either."""
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'aster_integrated_inquiry'))
import demo
import inquiry_r2 as r2


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def main():
    narrow, broad = [r2.parameterized_worlds(demo.PARTS,'11000','000',k) for k in (1,2)]
    check(set(narrow)==set(demo.worlds('11000','000')),'R1/R2')
    pair = (0,1)
    def read(worlds, retained, stage='now'):
        replies = {pair:False} if retained else {}
        result = {}
        for name in ('Fold','geometry_only_Ring'):
            def target(w):
                return demo.decision(stage,w[2])[name]
            info = r2.inspect(worlds,replies,() if retained else (pair,),target)
            direct = sorted({target(w) for w in worlds if not retained or w[0][0]!=w[0][1]})
            check(direct==list(info['values']),(stage,name))
            result[name] = direct
        return result

    before = read(narrow,True)
    removed = read(narrow,False)
    restored = read(narrow,True)
    # An old world and the new one may be any pair if no bridge is assumed.
    previous = r2.replay(narrow,{pair:False})
    free = {w for old in previous for w in narrow}
    fixed = {w for old in previous for w in narrow if old[0]==w[0]}
    check(free==set(narrow) and fixed==set(previous),'version projections')
    check(before==restored and before['Fold']==['S'],'restoration')
    check(removed['Fold']==['G','S'] and
          removed['geometry_only_Ring']==before['geometry_only_Ring'],'selectivity')
    changed = read(narrow,True,'withdraw_count')
    check(changed['Fold']==['G'],'target revision')
    twins = [w for w in broad if w[0]==(0,1,2,2,2) and (w[1],w[2]) in ((1,0),(0,1))]
    check(len(twins)==2 and all(r2.answer(twins[0],p)==r2.answer(twins[1],p)
                                 for p in r2.PAIRS),'identical answers')
    check(read(twins,True)['Fold']==['G','S'],'counterexample')
    print(json.dumps(dict(current=before,reply_removed=removed,restored=restored,
                          new_fixed_partition=read(fixed,True),new_unlinked=read(free,False),
                          count_withdrawn=changed,broader_fault_bound=read(broad,True),
                          same_partition_twins=twins),indent=2))


if __name__=='__main__':
    main()
