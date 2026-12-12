"""Only static source/fixture inventory. No execution of repository modules."""
import ast, hashlib, json, math, sys
from pathlib import Path
from collections import Counter
root=Path(sys.argv[1])
def unique(items):
    if len(dict(items))!=len(items):
        raise ValueError("duplicate key")
    return dict(items)
base=root/'research'
fixture=base/'L1_SCHEMA_FIXTURES.json'
d=json.loads(fixture.read_bytes(),object_pairs_hook=unique)
print('fixture SHA256',hashlib.sha256(fixture.read_bytes()).hexdigest())
valid=d['valid']
named=len(valid)
groups=len({r['compile_group'] for r in valid})
transport=sum(bool(r.get('transport')) for r in valid)
print('named, groups, maps',named,groups,transport)
print('max records, facts, edges, admitted, body',
      *[max(col) for col in zip(*[(len(g['vertices']),sum(v['kind']!='resource' for v in g['vertices']),
           len(g['edges']),len(g['admitted_ids']),max((len(e['premises']) for e in g['edges']),default=0))
          for g in [r['case']['graph'] for r in valid]])])
print('invalid',sorted(Counter(r['stage'] for r in d['invalid']).items()))
comp=rows=unique_comp=unique_rows=0
for n in range(4):
    s=n*2**n
    count=2**s if n<3 else 1+s+math.comb(s,2)
    labels=count*math.factorial(n)*4
    u=math.factorial(n)*((1+s)*(1 if n<2 else 2)+(count-1-s)*4)
    comp+=labels
    rows+=labels*2**n
    unique_comp+=u
    unique_rows+=u*2**n
print('grid scheduled vs distinct compile and case inputs',comp,rows,unique_comp,unique_rows)
nc, nv=comp+groups,rows+named
ni=len(d['invalid'])+6
aux=sum(r['kind']=='vector_raw' for r in d['invalid'])+1
calls=nc+aux+3+9+3
events=2+5*nv+rows+transport+3*nc+4*ni+aux+24+6+8+3+27+9
print('valid, compile groups, calls, events',nv,nc,calls,events)
tree=ast.parse((root/'lab0/runner.py').read_bytes())
pins={node.targets[0].id:ast.literal_eval(node.value) for node in tree.body
      if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name)
      and node.targets[0].id in ['EXPECTED_COMPILATIONS','EXPECTED_EVENTS','COUNTS']}
if (calls,events,(nv,nc))!=(pins['EXPECTED_COMPILATIONS'],pins['EXPECTED_EVENTS'],pins['COUNTS']['valid']):
    raise ValueError('runner constant drift')
for p in sorted((base/'freeze').glob('*receipt*.json'))+list((base/'freeze').glob('*reported.json')):
    r=json.loads(p.read_bytes())
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest(),r.get('status'))
