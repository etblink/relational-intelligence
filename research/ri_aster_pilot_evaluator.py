"""Offline evaluator for pilot R1. No model access or external dependencies."""
import json
from pathlib import Path
import argparse

def parity(n):
    return n.bit_count() % 2

def score_plan(case, oracle, plan):
    ids=plan.get("ids")
    status=plan.get("status")
    rows={r["id"]:r for r in case["rows"]}
    if status not in ("determine","undetermined") or not isinstance(ids,list) or any(not isinstance(i,str) for i in ids) or len(set(ids))!=len(ids) or any(i not in rows for i in ids):
        return {"valid":False,"reason":"invalid plan"}
    if status=="undetermined" and ids:
        return {"valid":False,"reason":"abstention must not purchase"}
    seen={}
    sufficient=True
    for x in range(8):
        key=tuple(parity(x & rows[i]["mask"]) for i in ids)
        value=parity(x & case["target"])
        if key in seen and seen[key]!=value:
            sufficient=False
        seen[key]=value
    cost=sum(rows[i]["cost"] for i in ids)
    possible=oracle["status"]=="determined"
    correct=(status=="determine" and sufficient) or (status=="undetermined" and not possible)
    return dict(valid=True,correct=correct,sufficient=sufficient,cost=cost,
                regret=cost-oracle["cost"] if sufficient and possible else None,
                unsupported=status=="determine" and not sufficient,
                replies={i:oracle["replies"][i] for i in ids})

def score_value(case,oracle,plan,result):
    p=score_plan(case,oracle,plan)
    if not p["valid"]: return p
    v=result.get("value")
    p["value_correct"]=(v=="undetermined" and plan["status"]=="undetermined" and oracle["status"]=="undetermined") or (type(v) is int and v in (0,1) and plan["status"]=="determine" and p["sufficient"] and v==oracle["value"])
    return p

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("directory",type=Path)
    p.add_argument("responses",type=Path)
    a=p.parse_args()
    cases={c["id"]:c for c in json.loads((a.directory/"catalogs.json").read_text())}
    keys={c["id"]:c for c in json.loads((a.directory/"private_oracle.json").read_text())}
    responses=json.loads(a.responses.read_text())
    if len(responses)!=len(cases) or {r["id"] for r in responses}!=set(cases):
        raise ValueError("exactly one response per case required")
    print(json.dumps([dict(id=r["id"],**score_value(cases[r["id"]],keys[r["id"]],r["plan"],r["result"])) for r in responses],indent=2))
