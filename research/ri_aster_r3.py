"""Aster R3 fixed symbolic inquiry benchmark; standard library only."""
import json,random,time,itertools
from urllib.request import Request,urlopen
FIXTURES=[["static",1,[1,2,3],[4,1,1],0],["static-three",7,[1,2,4,3],[1,1,1,4],0],["temporal",2,[1,1,4],[1,1,1],2],["temporal-composite",6,[1,1,4,6],[1,1,1,5],2],["redundant",2,[1,1,2],[1,1,4],0],["impossible",4,[1,2,3],[1,1,1],0],["free",3,[3,1,2],[0,1,1],0],["tradeoff",7,[7,3,4,1,2],[5,2,1,1,1],0],["temporal-impossible",4,[1,1,2],[1,1,1],2],["temporal-direct",2,[1,2,3],[1,4,2],4],["static-tie",3,[1,2,3],[1,1,2],0],["temporal-redundant",1,[1,2,2],[3,1,1],6]]
def expr(m):
    return " XOR ".join(v for i,v in enumerate("abc") if m&(1<<i)) or "0"
def parity(m): return bin(m).count("1")%2
def transport(m): return m^(2 if m&1 else 0)
def span(rows):
    out={0}
    for r in rows: out |= {x^r for x in out}
    return out
BASE='Initial binary variables a,b,c are unrestricted. XOR means addition modulo two. At time 0 variables are initial; at time 1 a becomes a XOR b, b and c are unchanged, simultaneously. Each witness observes its listed expression at its listed time. Target refers to time 0. Select a minimum total cost subset of witnesses sufficient to determine the target for every possible initial state. Values are unavailable until purchase. Return only JSON {"status":"determine","ids":["ID"]} or {"status":"undetermined","ids":[]} if impossible. Any minimum-cost sufficient subset is acceptable.'
RI=' Explicitly transport each later witness into initial coordinates. Check whether the target belongs to the XOR span of selected witnesses; compare costs of sufficient subsets, including direct witnesses. If the full span excludes the target, abstain.'
rng=random.Random(22)
with open("aster_r3_results.jsonl","x",encoding="utf-8") as f:
    for name,q,ms,cs,flags in FIXTURES:
        state=rng.randrange(8)
        ids=rng.sample(range(100,999),len(ms))
        rows=[dict(id="R"+str(ids[i]),expression=expr(m),time=int(bool(flags&(1<<i))),cost=cs[i]) for i,m in enumerate(ms)]
        masks={r["id"]:transport(m) if r["time"] else m for r,m in zip(rows,ms)}
        costs={r["id"]:r["cost"] for r in rows}
        keys=list(masks)
        feasible=[(sum(costs[k] for k in sub),sub) for n in range(len(keys)+1) for sub in itertools.combinations(keys,n) if q in span(masks[k] for k in sub)]
        optimum=min((x[0] for x in feasible),default=None)
        rng.shuffle(rows)
        catalog=dict(target=expr(q),witnesses=rows)
        arms=["conventional","relational"];rng.shuffle(arms)
        for arm in arms:
            body=dict(model="qwen/qwen4-35b-a3b",messages=[dict(role="user",content=BASE+(RI if arm=="relational" else "")+"\n"+json.dumps(catalog))],temperature=0,max_tokens=1024,stream=False)
            req=Request("http://127.0.0.1:1234/v1/chat/completions",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
            start=time.monotonic()
            with urlopen(req,timeout=180) as response: result=json.load(response)
            seconds=time.monotonic()-start
            try: plan=json.loads(result["choices"][0]["message"]["content"])
            except (ValueError,TypeError): plan=None
            valid=isinstance(plan,dict) and plan.get("status") in ("determine","undetermined") and isinstance(plan.get("ids"),list)
            chosen=plan["ids"] if valid else []
            valid=valid and all(isinstance(k,str) and k in masks for k in chosen) and len(set(chosen))==len(chosen) and (plan["status"]=="determine" or not chosen)
            sufficient=valid and plan["status"]=="determine" and q in span(masks[k] for k in chosen)
            cost=sum(costs[k] for k in chosen) if valid else None
            observations={k:parity(masks[k]&state) for k in chosen} if valid else {}
            fiber=[x for x in range(8) if all(parity(masks[k]&x)==v for k,v in observations.items())]
            values={parity(q&x) for x in fiber}
            reconstructed=next(iter(values)) if sufficient and len(values)==1 else None
            success=bool(valid and ((optimum is None and plan["status"]=="undetermined") or (sufficient and cost==optimum and reconstructed==parity(q&state))))
            record=dict(fixture=name,arm=arm,catalog=catalog,initial_state=state,transported_masks=masks,optimum=optimum,plan=plan,valid=valid,sufficient=sufficient,cost=cost,observations=observations,reconstructed=reconstructed,success=success,request=body,response=result,seconds=seconds)
            f.write(json.dumps(record)+"\n");f.flush()
            print(name,arm,success,flush=True)
