"""RI pilot R1: generate separate public catalogs and private oracle.
Standard library only. Run offline; never expose oracle to evaluated model.
"""
import argparse, itertools, json, random
from pathlib import Path

def span(rows):
    s={0}
    for r in rows:
        s |= {v ^ r["mask"] for v in s}
    return s

def oracle(rows,target):
    valid=[]
    for n in range(len(rows)+1):
        for subset in itertools.combinations(rows,n):
            if target in span(subset):
                valid.append((sum(r["cost"] for r in subset),sorted(r["id"] for r in subset)))
    if not valid:
        return {"status":"undetermined","cost":None,"sets":[]}
    cost=min(v[0] for v in valid)
    return {"status":"determined","cost":cost,"sets":[v[1] for v in valid if v[0]==cost]}

def generate(seed):
    rng=random.Random(seed)
    public=[]; private=[]
    for i in range(15):
        a,b,c=rng.sample([1,2,4],3)
        specs=[(a^b,1,"target"),(b,1,"aux"),(a,3,"target"),(a^b^c,1,"target")]
        if i==12: specs[2]=(a,0,"target")
        if i==13: specs=[(a^b,1,"target"),(c,1,"aux"),(a^b^c,2,"target")]
        if i==14: specs[2]=(a,1,"target")
        rows=[dict(id=f"r{j}",mask=m,cost=k,key=key) for j,(m,k,key) in enumerate(specs)]
        rng.shuffle(rows)
        ids=rng.sample(range(100,999),len(rows))
        for r,j in zip(rows,ids): r["id"]=f"R{j}"
        truth=rng.randrange(8)
        case=f"C{i+1:02}"
        public.append(dict(id=case,target=a,rows=rows))
        result=oracle(rows,a)
        result.update(id=case,value=(truth&a).bit_count()%2,
                      replies={r["id"]:(truth&r["mask"]).bit_count()%2 for r in rows})
        private.append(result)
    return public,private

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--seed",type=int,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    public,private=generate(args.seed)
    args.output.mkdir(parents=True,exist_ok=False)
    for name,data in [("catalogs.json",public),("private_oracle.json",private)]:
        (args.output/name).write_text(json.dumps(data,indent=2)+"\n")
