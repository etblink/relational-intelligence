"""Run from the study directory. Use forward then reverse as separate processes."""
import csv
import json
import sys
from collections import Counter,defaultdict
from itertools import combinations

import memory as m
import reference


def check(ok,message):
    if not ok:
        raise AssertionError(message)


def fmt(w):
    return '?' if w is None else ' '.join(map(str,w))


def controls():
    e,f,g = m.DIRECTIONS[:3]
    diag = m.DIRECTIONS[3]
    w = (1,0,1)
    a = m.step(w,e,0)
    check(m.step(a,e,0,e)==a,'redundancy')
    try:
        m.step(a,e,1,e)
    except ValueError:
        pass
    else:
        raise AssertionError('contradiction')
    # Original row cannot be restored literally while preserving the later sum.
    check(m.dot(w,diag)!=0 and m.step(a,diag,0,e)==a,'historical conflict')
    check(m.step(w,diag,0)!=w and m.step(w,f,0)==w,'overlap and independent')
    check(m.step((0,0,1),e,0)==(0,0,1),'no change')
    for code in (-1,1):
        try:
            m.select([w],m.identity,code)
        except ValueError:
            continue
        raise AssertionError('invalid code')
    # Endpoints have the same current row and latest predecessor, different targets.
    book = m.second_book(e,f,0)
    candidates = [b for a,b in book[(0,0,0)] if a==(0,0,0)]
    check(len(set(candidates))==3,'latest collision')


def run(order):
    pairs = list(combinations(range(len(m.DIRECTIONS)),2))
    if order=='reverse':
        pairs = [(j,i) for i,j in pairs]
    elif order!='forward':
        raise ValueError('order')
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['r','s','b','original','first','current','withdraw_first',
                     'subtract_first','none','latest','selective','either','packed'])
    # Each policy field gives code, withdraw-first answer and withdraw-second answer.
    totals,limits = Counter(),Counter()
    maxima = {}
    scores = {k:Counter() for k in m.KEY}
    by_type = defaultdict(Counter)
    def record(name,count,example):
        if count>limits[name]:
            limits[name]=count
            maxima[name]=example
    scores['packed'] = Counter()
    public = set()
    first_books = [m.first_book(r) for r in m.DIRECTIONS]
    for i,book in enumerate(first_books):
        for row,origins in book.items():
            record('first',len(origins),[i,fmt(row)])
    for i,j in pairs:
        r,s = m.DIRECTIONS[i],m.DIRECTIONS[j]
        group = 'orthogonal' if m.dot(r,s)==0 else 'overlap'
        for b in (-1,0,1):
            fbook,book = first_books[i],m.second_book(r,s,b)
            totals['public_direction_settings']+=1
            truth = defaultdict(list)
            for w in m.DOMAIN:
                before,current,survivor = reference.replay(w,r,s,b)
                check(before==m.step(w,r,0) and current==m.step(before,s,b,r)
                      and survivor==m.step(w,s,b),'reference mismatch')
                truth[current].append((before,survivor))
            check(dict(truth)==dict(book),'fibers')
            for current,states in truth.items():
                totals['public_classes']+=1
                public.add(current)
                for key in ('latest','selective','either'):
                    count = len(set(map(m.KEY[key],states)))
                    record(key,count,[i,j,b,fmt(current)])
                record('history',len(states),[i,j,b,fmt(current)])
                # If the archive must always return the latest predecessor,
                # it must split distinct predecessor classes. With 8 labels,
                # a nine-pair class forces at least two joint answers to collide.
                check(len(states)==len(set(states)),'joint recovery')
                if len(states)>8:
                    check(len(states)==9,'joint capacity')
                    totals['classes_over_3_bits']+=1
            for w in m.DOMAIN:
                totals['cases']+=1
                by_type[group]['cases']+=1
                data = []
                for method in m.KEY:
                    st = m.first(w,r,fbook,method)
                    state = m.second(st,r,s,b,fbook,book,method)
                    got,other,held = m.read(state,book,method)
                    current,msg = state
                    before = st[0]
                    survivor = m.step(w,s,b)
                    check(held==current and m.dot(held,r)==0 and m.dot(held,s)==b,'hold')
                    compatible = [pair for pair in truth[current] if
                                  m.KEY[method](pair)==m.KEY[method]((before,survivor))]
                    for task,value,answer,index in [('first',got,survivor,1),
                                                     ('second',other,before,0)]:
                        expected = {pair[index] for pair in compatible}
                        check((value is None)==(len(expected)>1),'abstention')
                        check(value is None or value==answer,'wrong definite answer')
                        if value is not None:
                            check(m.dot(value,s if index else r)==(b if index else 0),'damage')
                        scores[method][task+('_unresolved' if value is None else '_exact')]+=1
                    if method in ('selective','either'):
                        check(got is not None,'selective guarantee')
                    if method in ('latest','either'):
                        check(other is not None,'latest guarantee')
                    data.append(str(msg)+'|'+fmt(got)+'|'+fmt(other))
                st = m.first(w,r,fbook,'latest')
                held,msg = m.packed_second(st,r,s,b,fbook,book)
                got,other = m.packed_read((held,msg),book)
                check(held==current and 0<=msg<8 and other==before,'packed history')
                check(got is None or got==survivor,'packed target')
                scores['packed']['first_unresolved' if got is None else 'first_exact']+=1
                scores['packed']['second_exact']+=1
                data.append(str(msg)+'|'+fmt(got)+'|'+fmt(other))
                naive = tuple(x-y+z for x,y,z in zip(current,before,w))
                outcome = ('exact' if naive==survivor else
                           'survives_but_wrong' if m.dot(naive,s)==b else 'broken')
                by_type[group][outcome]+=1
                totals['naive_'+outcome]+=1
                totals['unchanged_first']+=int(before==w)
                totals['literal_original_conflicts']+=int(m.dot(w,s)!=b)
                writer.writerow([i,j,b,fmt(w),fmt(before),fmt(current),fmt(survivor),
                                 fmt(naive),*data])
    check(totals['cases']==2916,'design')
    check(scores['packed']['first_unresolved']==2*totals['classes_over_3_bits'],
          'capacity limit')
    totals['distinct_live_rows'] = len(public)
    print(json.dumps(dict(order=order,totals=totals,methods=scores,subtraction=by_type,
                          max_labels=limits,first_max_examples=maxima),indent=2),file=sys.stderr)


if __name__=='__main__':
    controls()
    run(sys.argv[1])
