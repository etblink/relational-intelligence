"""Judge, finite challenges and combinatorial cross-check for RI-WD-03."""
from collections import Counter
from functools import cache
from hashlib import sha1
from itertools import combinations, permutations, product
import json
from pathlib import Path
from sympy import Matrix

from learn import accepts, compile_test, discover

EDGES = list(combinations(range(6), 2))
POOL = (1,)*6
ROOT = Path(__file__).resolve().parents[2] / 'quantum_information'


def archive():
    raw = (ROOT / "bfss_witness_scrambling_results.json").read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == "19b9faa1e865c654b7e560c13cd5e4bb1c9440b2"
    data = json.loads(raw)
    terms = data['originalTerms'] + data['transformedTerms']
    assert len(terms) == len({m for m,_ in terms}) == 6
    assert all(r == 0 and abs(s) == 1 for _,(r,s) in terms)
    # The coordinate is the signed contribution to D(X) or D(Y).
    # Directly evaluate D on the two original sparse expansions.
    def judge(point):
        d = {m: v*s for (m,(_,s)),v in zip(terms,point)}
        return [sum(d[m]*s for m,(_,s) in data[name])
                for name in ('originalTerms','transformedTerms')] == [0,1]
    return terms, judge


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def add(a, b):
    return tuple(x+y for x,y in zip(a,b))


def move(i,j):
    return tuple(int(k==i)-int(k==j) for k in range(6))


def pooled(x):
    return sum(x) == 1


def defect_table(group):
    # Every alternative menu cheaper than three receives a concrete
    # indistinguishable pair. This check uses no linear algebra package.
    differences = [v for v in product(range(-1,2),repeat=6)
                   if sum(v) == 0 and dot(group,v)]
    def defect(menu):
        return next((v for v in differences if all(v[i]+v[j]==0 for i,j in menu)),None)
    return defect


def show(matrix):
    return [[str(x) for x in row] for row in matrix.tolist()]


def experiment():
    terms, judge = archive()
    anchor = (0,0,0,1,0,0)
    assert judge(anchor)
    result = discover(anchor, judge)
    assert result['status'] == 'identified'
    criterion = compile_test(result)
    wrong = next(add(anchor,move(i,j)) for i,j,ok in result['trace'] if not ok)
    assert pooled(wrong) and not judge(wrong) and not accepts(criterion,wrong)
    confusion = Counter()
    for x in product(range(-2,3),repeat=6):
        correct = judge(x)
        for label, answer in [('pool',pooled(x)),('repaired',accepts(criterion,x))]:
            confusion[label+'_'+('true' if correct==answer else 'false')+
                      ('_accept' if answer else '_reject')] += 1
            if label=='repaired':
                assert answer==correct

    # Relabelings that leave the same protected positions and anchor
    # have identical function tables. Cache those only.
    @cache
    def inspect(group, start):
        def truth(x):
            return pooled(x) and dot(group,x)==0
        learned = discover(start,truth)
        assert learned['status']=='identified'
        # A fixed schedule asks every question, ignoring early stopping.
        fixed = [truth(add(start,move(*ij))) for ij in EDGES]
        assert fixed.count(True)==6
        assert all(fixed[EDGES.index((i,j))]==ok for i,j,ok in learned['trace'])
        assert all(dot(row,group)==sum(row)==0 for row in learned['span'].tolist())
        assert learned['span'].rows==4 and learned['span'].rank()==4
        rule = compile_test(learned)
        # Check actual readout against the group constraints on a basis of
        # accepted directions and against the anchor and two independent errors.
        assert accepts(rule,start)
        for row in learned['span'].tolist():
            assert accepts(rule,add(start,row))
        response = rule['normals'] * Matrix.hstack(Matrix(POOL), Matrix(group))
        assert response.det()!=0
        assert len(rule['pairs'])==3
        return len(learned['trace']), rule['pairs']

    costs = Counter()
    distinct = {}
    for order in permutations(range(6)):
        group = tuple(int(k<3) for k in order)
        start = tuple(anchor[k] for k in order)
        q, pairs = inspect(group,start)
        costs[q] += 1
        if group in distinct:
            assert distinct[group]==pairs
        distinct[group] = pairs
    assert len(distinct)==20
    rejected = 0
    for group,pairs in distinct.items():
        defect = defect_table(group)
        for k in range(len(pairs)):
            for menu in combinations(EDGES,k):
                assert defect(menu) is not None
                rejected += 1
    loss = []
    for pair in criterion['pairs']:
        rest = [e for e in criterion['pairs'] if e!=pair]
        v = defect_table((1,1,1,0,0,0))(rest)
        assert pooled(add(anchor,v)) and not judge(add(anchor,v))
        loss.append(dict(lost=pair,undetected_change=v))

    # Independent fixed schedule bound. For every possible split, each
    # triple must have two internal edges to span its two differences.
    triples = [sum(1<<EDGES.index(e) for e in combinations(t,2))
               for t in combinations(range(6),3)]
    fixed_cost = Counter(mask.bit_count() for mask in range(1<<15)
                         if all((mask & t).bit_count()>=2 for t in triples))

    controls = {}
    suffices = discover(anchor,pooled)
    assert suffices['status']=='identified' and not compile_test(suffices)['pairs']
    controls['sufficient_pool_queries'] = len(suffices['trace'])
    early = discover(anchor,judge,budget=len(result['trace'])-1)
    assert early['status']=='unresolved' and compile_test(early) is None
    controls['one_query_short'] = [early['lower'],early['upper']]
    # A membership oracle can reject every allowed transfer for many
    # distinct affine acceptance sets, even of the same dimension.
    def tilted(weights):
        return lambda x: pooled(x) and dot(weights,x)==dot(weights,anchor)
    first,second = tilted(range(6)),tilted((0,1,3,2,4,5))
    left,right = [discover(anchor,f) for f in (first,second)]
    assert left['trace']==right['trace'] and len(left['trace'])==15
    assert left['status']==right['status']=='unresolved'
    assert compile_test(left) is compile_test(right) is None
    witness = add(anchor,(1,-2,1,0,0,0))
    assert first(witness) and not second(witness)
    controls['ambiguous'] = dict(queries=len(left['trace']),disagreement=witness)
    # One hidden exception violates affinity, with identical query replies.
    exception = (0,0,0,0,0,1)
    assert judge(exception)
    nonlinear = discover(anchor,lambda x: judge(x) and x!=exception)
    assert nonlinear['trace']==result['trace']
    assert accepts(compile_test(nonlinear),exception)
    controls['nonaffine_false_accept'] = exception
    return dict(anchor=anchor, order=[m for m,_ in terms], false_pass=wrong,
                trace=result['trace'], bounds=[result['lower'],result['upper']],
                pairs=criterion['pairs'], factors=show(criterion['factor']),
                normals=show(criterion['normals']), expected=show(criterion['expected']),
                cube={a+'_'+b+'_'+c:confusion[a+'_'+b+'_'+c] for a,b,c in
                      product(('pool','repaired'),('true','false'),('accept','reject'))},
                orderings=sum(costs.values()), query_histogram=dict(costs),
                fixed_schedules_by_cost=dict(fixed_cost), cheaper_menus_refuted=rejected,
                loss=loss, controls=controls)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    print(json.dumps(experiment(),indent=2,sort_keys=True))
