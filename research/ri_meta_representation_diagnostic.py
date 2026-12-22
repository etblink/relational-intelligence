"""Paired representation diagnostic, fixed sufficient witnesses, local Qwen."""
import itertools,json,random,time
from urllib.request import Request,urlopen

BASE='All eight assignments of binary variables a,b,c are possible. Each observation is the XOR of the variables in its functional. XOR of observation values corresponds to XOR of their functionals. Recover the target using the supplied observations. Return only JSON {"value":0} or {"value":1}, or {"value":"undetermined"} if not recoverable.'
NUM=' Functionals are integer bitmasks, not bit indices: 1=a, 2=b, 4=c; combined masks select all set bits.'
SYM=' Functionals are symbolic expressions using a,b,c and XOR; combined expressions select all listed variables.'
def symbolic(m):
    return " XOR ".join(v for i,v in enumerate("abc") if m & (1<<i))
rng=random.Random(19)
# Six distinct target/witness configurations, four observation patterns each.
fixtures=[(1,6),(2,5),(4,3),(3,4),(5,2),(6,1)]
with open("meta_representation_results.jsonl","x",encoding="utf-8") as f:
    for j,(target,left) in enumerate(fixtures):
        right=target^left
        for u,v in itertools.product((0,1),repeat=2):
            arms=["numeric","symbolic"];rng.shuffle(arms)
            for arm in arms:
                encode=symbolic if arm=="symbolic" else lambda m:m
                case={"target":encode(target),"witnesses":[{"id":"R17","functional":encode(left),"observation":u},{"id":"R83","functional":encode(right),"observation":v}]}
                prompt=BASE+(SYM if arm=="symbolic" else NUM)+"\n"+json.dumps(case)
                body={"model":"qwen/qwen4-35b-a3b","messages":[{"role":"user","content":prompt}],"temperature":0,"max_tokens":1024,"stream":False}
                req=Request("http://127.0.0.1:1234/v1/chat/completions",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
                start=time.monotonic()
                with urlopen(req,timeout=180) as response:
                    result=json.load(response)
                elapsed=time.monotonic()-start
                raw=result["choices"][0]["message"].get("content")
                try:
                    parsed=json.loads(raw)
                    correct=isinstance(parsed,dict) and type(parsed.get("value")) is int and parsed["value"]==(u^v)
                except (ValueError,TypeError):
                    correct=False
                f.write(json.dumps(dict(fixture=j,target=target,masks=[left,right],pattern=[u,v],arm=arm,expected=u^v,correct=correct,request=body,response=result,seconds=elapsed))+"\n")
                f.flush()
                print(j,u,v,arm,correct,flush=True)
