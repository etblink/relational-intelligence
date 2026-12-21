"""Re-extract and reduce the pinned donor's finite-field images in disposable copies."""
from collections import defaultdict
from hashlib import sha1
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

FILES = {
    "o5_singlet_reduction/howe_model.py": "4015b1f3079c4250be9caa0cbe7f9280e7536f1d",
    "o5_mass_native_check/ops.py": "4eb2715d6f38e5d2f3f15fc516826202fd09ad36",
    "o5_singlet_reduction/exact_uniqueness_certificate.py": "f96007c572c80c14e8a1f304349a1882bf3f7604"
}
P = 2147483497
D = 16
UNITS = [tuple(int(i == j) for i in range(D)) for j in range(D)]
WRAPPER = """
import contextlib, io, json, runpy
with contextlib.redirect_stdout(io.StringIO()):
    state = runpy.run_path('exact_uniqueness_certificate.py')
print(json.dumps([state['report'],state['images']]))
"""


def extract(source, mix):
    import os
    with TemporaryDirectory() as td:
        for name, digest in FILES.items():
            data = (source/name).read_bytes()
            if sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() != digest:
                raise ValueError('donor mismatch '+name)
            path = Path(td)/name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
        text = subprocess.check_output([sys.executable,'-B','-c',WRAPPER],
            cwd=Path(td)/'o5_singlet_reduction',
            env=dict(os.environ,O5_MIX=mix,OPENBLAS_NUM_THREADS='1'))
    report, images = json.loads(text)
    assert report['prime']==P and len(images)==D and report['mixing_generator']==mix
    rows = {int(m):tuple(im.get(m,0) for im in images)
            for m in set().union(*images)}
    return report,rows


def reduce_row(row, pivots):
    v = list(row)
    for i,b in sorted(pivots.items()):
        if v[i]:
            v = [(x-v[i]*y)%P for x,y in zip(v,b)]
    return v


def insert(row, pivots):
    v = reduce_row(row,pivots)
    if not any(v):
        return False
    i = next(j for j,x in enumerate(v) if x)
    scale = pow(v[i],-1,P)
    pivots[i]=[(x*scale)%P for x in v]
    return True


def audit(source,mix):
    report,rows = extract(source,mix)
    pivots = {}
    selected = []
    by_weight = defaultdict(dict)
    local = defaultdict(list)
    counts = defaultdict(int)
    for key,row in sorted(rows.items()):
        n=key.bit_count()
        counts[n]+=1
        if insert(row,pivots):
            selected.append(key)
        if insert(row,by_weight[n]):
            local[n].append(key)
    # Confirm that the sector support bound applies to all raw equations.
    sector=[k for k,d in enumerate(report['model_invariant_dims_Fp']) for _ in range(d)]
    for m,row in rows.items():
        n=m.bit_count()
        assert n in (2,6,10,14,18,22)
        assert all(4*sector[i] in (n-2,n+2) for i,x in enumerate(row) if x)
        assert not any(reduce_row(row,by_weight[n]))
    assert len(pivots)==report['G03_rank_Fp']
    result = dict(rank=len(pivots),nonzero_rows=len(rows),rows_per_weight=dict(counts),
                  sector_dims=report['model_invariant_dims_Fp'])
    if not pivots:
        return result
    assert len(pivots)==15
    assert insert(UNITS[0],pivots)
    # Solve 15 homogeneous equations with first coordinate fixed to one.
    eqs = {}
    for row,rhs in [(UNITS[0],1)]+[(rows[m],0) for m in selected]:
        assert insert((*row,rhs),eqs)
    vec = [0]*D
    for i,v in sorted(eqs.items(),reverse=True):
        vec[i] = (v[-1]-sum(x*y for x,y in zip(v,vec)))%P
    assert vec[0]==1
    assert all(sum(x*y for x,y in zip(row,vec))%P==0 for row in rows.values())
    result.update(direction=vec,independent_rows=selected,
                  bases={n:[[m,rows[m]] for m in keys] for n,keys in local.items()})
    # Exhaust sets of output occupation numbers, always retaining the anchor.
    groups=sorted(local)
    trials=[]
    for k in range(len(groups)+1):
        for subset in combinations(groups,k):
            basis={0:UNITS[0]}
            for n in subset:
                for m in local[n]:
                    insert(rows[m],basis)
            fixed=[i for i,row in enumerate(UNITS) if not any(reduce_row(row,basis))]
            trials.append(dict(keep=subset,dimension=D-len(basis),fixed=fixed))
    result['subsets']=trials
    return result


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    out={}
    for mix in ('0,3','0,1','2,8'):
        out[mix]=audit(Path(sys.argv[1]).resolve(),mix)
        print(mix,out[mix]['rank'],out[mix]['nonzero_rows'],file=sys.stderr,flush=True)
    assert out['0,3']['direction']==out['2,8']['direction']
    print(json.dumps(out,indent=1,sort_keys=True))
