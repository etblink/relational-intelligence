"""META reconstruction diagnostic. Run locally with LM Studio. No dependencies."""
import itertools,json,random,time
from urllib.request import Request,urlopen

BASE='Using the catalog, plan and purchased observations, return only JSON {"value":0}, {"value":1}, or {"value":"undetermined"}. Do not invent missing values.'
SEM=' Masks, including the target, are integer bitmasks, not bit indices. Bit 0=a, bit 1=b, bit 2=c. Each observation is the XOR (parity) of the hidden bits selected by its mask. XOR of observation values corresponds to XOR of their masks.'
rng=random.Random(0)
with open("meta_reconstruction_results.jsonl","x",encoding="utf-8") as f:
    for target in (1,2,4):
        other=next(x for x in (1,2,4) if x!=target)
        for u,v in itertools.product((0,1),repeat=2):
            case={"catalog":{"id":f"T{target}-{u}{v}","target":target,"rows":[{"id":"R101","mask":other,"cost":1,"key":"aux"},{"id":"R202","mask":other^target,"cost":1,"key":"target"}]},"plan":{"status":"determine","ids":["R101","R202"]},"observations":{"R101":u,"R202":v}}
            # Neutral identifier: do not encode hidden values in model-visible case.
            case["catalog"]["id"]=f"T{target}"
            arms=["original","semantic"];rng.shuffle(arms)
            for arm in arms:
                prompt=BASE+(SEM if arm=="semantic" else "")+"\n"+json.dumps(case)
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
                record={"target":target,"pattern":[u,v],"arm":arm,"expected":u^v,"correct":correct,"request":body,"response":result,"seconds":elapsed}
                f.write(json.dumps(record)+"\n");f.flush()
                print(target,u,v,arm,correct,flush=True)
