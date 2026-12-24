"""Candidate offline LM Studio pilot driver. Explicit invocation only."""
import argparse, json, time, random
from pathlib import Path
from urllib.request import Request, urlopen
from ri_aster_pilot_evaluator import score_plan, score_value

SHARED = """All eight binary states are possible. Masks encode GF(2) functionals: bit 0=a, bit 1=b, bit 2=c. An observation is parity of the selected hidden bits. Determine whether the target can be recovered. Select a sufficient set of record IDs minimizing total acquisition cost. Inspect every record regardless of key; use any reasoning strategy. No hidden values are available yet."""
REL = """ Identify the target functional. Compare candidate witness sets by whether any two possible states with identical selected observations can differ on the target. Reject insufficient sets, compare costs of sufficient sets, and select a cheapest set."""
FINAL = """ Return only a JSON object with status "determine" and ids containing record IDs copied from the catalog. If no set suffices, return exactly {"status":"undetermined","ids":[]}."""
STAGE2 = 'Using the catalog, plan and purchased observations, return only JSON {"value":0}, {"value":1}, or {"value":"undetermined"}. Do not invent missing values.'

def call(model, prompt, budget):
    body=dict(model=model,messages=[dict(role="user",content=prompt)],temperature=0,max_tokens=budget,stream=False)
    req=Request("http://127.0.0.1:1234/v1/chat/completions",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    start=time.monotonic()
    with urlopen(req,timeout=180) as f:
        response=json.load(f)
    elapsed=time.monotonic()-start
    raw=response["choices"][0]["message"]["content"]
    try:
        parsed=json.loads(raw)
        if not isinstance(parsed,dict): parsed={}
    except (ValueError,TypeError): parsed={}
    return parsed,dict(raw=raw,usage=response.get("usage"),seconds=elapsed,model=response.get("model"))

def run(directory, output, model, budget, seed):
    cases=json.loads((directory/"catalogs.json").read_text())
    keys={r["id"]:r for r in json.loads((directory/"private_oracle.json").read_text())}
    rng=random.Random(seed)
    with output.open("x",encoding="utf-8") as f:
        for case in cases:
            arms=["B","C"]; rng.shuffle(arms)
            for arm in arms:
                plan,trace1=call(model,SHARED+(REL if arm=="C" else "")+FINAL+"\n"+json.dumps(case),budget)
                p=score_plan(case,keys[case["id"]],plan)
                result={}; trace2=None
                if p["valid"]:
                    result,trace2=call(model,STAGE2+"\n"+json.dumps(dict(catalog=case,plan=plan,observations=p["replies"])),budget)
                score=score_value(case,keys[case["id"]],plan,result)
                f.write(json.dumps(dict(id=case["id"],arm=arm,plan=plan,result=result,score=score,stage1=trace1,stage2=trace2,requested_model=model,budget=budget,order_seed=seed))+"\n")
                f.flush()

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("directory",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--model",required=True)
    p.add_argument("--budget",type=int,default=512)
    p.add_argument("--order-seed",type=int,required=True)
    a=p.parse_args()
    if a.budget<=0: p.error("budget must be positive")
    run(a.directory,a.output,a.model,a.budget,a.order_seed)
