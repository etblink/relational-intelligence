"""One source intervention, two real consumers, and an older point witness."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT / 'assumption_diagnosis'
PINS = {
    'audit.py': 'c124df288a6ed8c535fbfe3f07feaf50476f007363c7a71163b941a62de51485',
    'distance.py': 'fe8a603690c0b2dfd012487d9aace6d73226e84a2ec3e1abc2ae57f97fc02f7b',
    'diagnose.py': '501c0696ebfaefb11c3ae84f9652b22ea6595206ade7932e7c8c487e340799da',
    'results.json': '0589b73a2c7cf7692597228ac729ba6c803b29fb8c8cb011bf33004c2777a4a0',
    'distance.json': 'ef4aed1c624d1f80f44550037e8a22894ec2a049d7760faad6642fafde879ae6',
    '../evidence_adequacy/receipt.json': 'e5895de76b986cc7b2270903b83570e296838ace3cd18e9da08d86e6adf8611b',
}
TARGET = 'cubic=z[1]*z[4]*(z[1]-1)'
CASES = {'original':TARGET,
         'equivalent':'cubic=(z[1]-1)*z[4]*z[1]',
         'wrong_shift':'cubic=z[1]*z[4]*(z[1]+1)'}


def oracle():
    # Separate construction of the radius-two domain. The two group
    # sums vanish. At most two units of positive displacement can move.
    triples = [x for x in product(range(-2,3),repeat=3) if sum(x)==0]
    return {u+v:(u[1] not in (0,1) and v[1]!=0)
            for u,v in product(triples,repeat=2)
            if sum(max(0,t) for t in u+v)<=2}


def execute(cwd,*args):
    return subprocess.check_output([sys.executable,'-B',*args],cwd=cwd)


def run_case(label, expression, witness):
    with TemporaryDirectory() as tmp:
        work = Path(tmp)/'assumption_diagnosis'
        work.mkdir()
        for name in ('diagnose.py','distance.py','../criterion_repair/result.json',
                     '../criterion_repair/followup.json','../evidence_adequacy/planner.py',
                     '../evidence_adequacy/audit_evidence.py'):
            (work/name).parent.mkdir(exist_ok=True)
            shutil.copyfile(OLD/name,work/name)
        source = (OLD/'audit.py').read_text()
        assert source.count(TARGET)==1
        (work/'audit.py').write_text(source.replace(TARGET,expression))
        records = json.loads(execute(work,'-c',"""
import audit, distance, json
assert distance.planted is audit.planted
print(json.dumps([[z,audit.planted(z)] for z in audit.points]))
"""))
        points = {tuple(z):case for z,case in records}
        reference = oracle()
        assert len(records)==len(points)==len(reference)==73 and points.keys()==reference.keys()
        different = sorted(z for z in reference if bool(points[z]['cubic'])!=reference[z])
        other = [[z,{k:v for k,v in row.items() if k!='cubic'}] for z,row in records]
        audit = execute(work,'audit.py')
        distance = execute(work,'distance.py')
        prior = json.loads((OLD/'distance.json').read_bytes())
        after = json.loads(distance)
        changed_fields = sorted(k for k in prior.keys()|after.keys() if prior.get(k)!=after.get(k))
        a = json.loads(audit)
        return dict(shift_expression=expression,shared_function_checked=True,
                    other_inputs_sha256=sha256(json.dumps(other,sort_keys=True).encode()).hexdigest(),
                    audit_bytes_match=audit==(OLD/'results.json').read_bytes(),
                    distance_bytes_match=distance==(OLD/'distance.json').read_bytes(),
                    audit_sha256=sha256(audit).hexdigest(),distance_sha256=sha256(distance).hexdigest(),
                    changed_distance_fields=changed_fields,
                    minimum_degree=a['by_case']['cubic']['compatible_degree_0_to_4'].index(True),
                    distance=after['distance'],failures=after['target_rejections'],
                    earlier_point_value=points[witness]['cubic'],changed_points=different)


def main():
    for name,pin in PINS.items():
        assert sha256((OLD/name).read_bytes()).hexdigest()==pin,name
    previous=json.loads((ROOT/'evidence_adequacy/receipt.json').read_text())['cubic_omission']
    witness=tuple(previous['counterexample'])
    assert previous['veto_value']==2 and oracle()[witness]
    outcomes = {label:run_case(label,code,witness) for label,code in CASES.items()}
    assert len({r['other_inputs_sha256'] for r in outcomes.values()})==1
    for label in ('original','equivalent'):
        r=outcomes[label]
        assert r['audit_bytes_match'] and r['distance_bytes_match']
        assert r['earlier_point_value']==2 and not r['changed_points']
    assert outcomes['wrong_shift']['changed_points']
    return dict(prior_witness=witness,expected_value=2,cases=outcomes)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(main(),indent=2,sort_keys=True))
