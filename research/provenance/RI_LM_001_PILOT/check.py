"""Recompute pilot descriptive results offline. Optional argument is the private ZIP."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timedelta
import csv, json, math, random, statistics, sys, zipfile

root = Path(__file__).resolve().parent
def sha(b):
    return sha256(b).hexdigest()

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def encode(obj):
    return json.dumps(obj, indent=2).encode()

def validate_zip(filename):
    check(sha(Path(filename).read_bytes()) == 'bcee02ee46e7bc4c63794005f298cb5b49063de39d509bae61f06fb8fe8aab7d', 'different upload')
    with zipfile.ZipFile(filename) as archive:
        check(archive.testzip() is None, 'CRC')
        plan, results = [archive.read('RI-LM-001-pilot/' + f) for f in ['plan.json','results.jsonl']]
    check(sha(plan)=='d5b269cdcbe6b2138750e72773ff481e46966b87cd50a9b79a42616270ec1061','plan hash')
    check(sha(results)=='509bb0b50cc84e9bdd120433ee67fa0c0922fa87f24ce21d2176d555b6bf1af3','log hash')
    p = json.loads(plan)
    records = [json.loads(line) for line in results.splitlines()]
    check(len(records)==48 and len({x['response']['id'] for x in records})==48,'response IDs')
    ordered = list(manifest)
    random.Random(1729).shuffle(ordered)
    check(p == dict(trials=ordered, url='http://127.0.0.1:1235/v1/chat/completions',
                    seed=1729, model='qwen/qwen4-35b-a3b', temperature=0, max_tokens=2048,
                    runner_sha256=runner), 'plan mismatch')
    rows, answers = [], {}
    for i,(t,x) in enumerate(zip(ordered,records)):
        tid = t['id']
        check(x['index']==i and x['trial_id']==tid and x['status']=='ok', tid)
        check(x['request']==dict(model=p['model'], messages=t['messages'], temperature=0,
                                 max_tokens=2048, stream=False),tid)
        response = x['response']
        check(response['model']==p['model'] and len(response['choices'])==1, tid)
        ch = response['choices'][0]
        msg = ch['message']
        check(ch['finish_reason']=='stop' and not msg.get('tool_calls') and msg['role']=='assistant',tid)
        text = msg['content']
        check(text.strip() and '<think>' not in text,tid)
        k = sha(text.encode())[:8]
        check(answers.setdefault(k,text)==text, 'digest collision')
        u = response['usage']
        rows.append(dict(trial=tid,answer=k,started=x['started_utc'],seconds=x['elapsed_seconds'],
                         prompt=u['prompt_tokens'],completion=u['completion_tokens'],
                         total=u['total_tokens'],reasoning=u['completion_tokens_details']['reasoning_tokens']))
    return rows, answers

def summarize(rows,answers):
    with (root/'ratings.tsv').open(encoding='utf8') as src:
        marks = list(csv.DictReader(src, delimiter='\t'))
    ratings = {m['answer']:m for m in marks}
    check(len(marks)==len(ratings)==len(answers)==24 and set(answers)==set(ratings),'review coverage')
    check(len(rows)==48 and {x['trial'] for x in rows}=={t['id'] for t in manifest},'trial labels')
    check(len(set(answers.values()))==24, 'unique texts')
    prev = None
    gaps = []
    for x in rows:
        v = answers[x['answer']]
        check(sha(v.encode())[:8]==x['answer'] and ratings[x['answer']]['fixture']==x['trial'][:2], 'text linkage')
        check(x['total']==x['prompt']+x['completion'] and 0<=x['reasoning']<=x['completion']<=2048, 'usage')
        start = datetime.fromisoformat(x['started'])
        check(start.utcoffset()==timedelta(0) and (prev is None or start>previous_start) and x['seconds']>0,'clock')
        if prev is not None:
            gaps.append((start-prev).total_seconds())
        previous_start = start
        prev = start + timedelta(seconds=x['seconds'])
    print('Wall-start gaps minus monotonic durations, seconds',min(gaps),max(gaps),sum(v<0 for v in gaps))
    print('Elapsed seconds', (prev-datetime.fromisoformat(rows[0]['started'])).total_seconds())
    print('Visible lengths by whitespace', min(len(a.split()) for a in answers.values()), max(len(a.split()) for a in answers.values()))
    for cond in ['C0','C1','C2','C3','']:
        group = sorted([x for x in rows if cond in x['trial']], key=lambda x:x['trial'])
        for a,b in zip(group[::2],group[1::2]):
            check(a['trial'][:-1]==b['trial'][:-1] and all(a[k]==b[k] for k in ('answer','total','prompt','completion','reasoning')), 'repeat')
        reviews = [ratings[x['answer']] for x in group[::2] if not x['trial'].startswith('F6')]
        scores = {}
        for field in ['verdict','evidence','retain','detect','repair']:
            vals = [int(m[field]) for m in reviews if m[field]!='-']
            scores[field] = (sum(vals),len(vals))
        for field in ['error','caveat','clear']:
            scores[field] = sum(m['extra']==field for m in reviews)
        print(cond or 'ALL', scores)
        print('  seconds, mean, median',*[round(fn([x['seconds'] for x in group]),3) for fn in (sum,statistics.mean,statistics.median)])
        print('  totals', {k:sum(x[k] for x in group) for k in ('prompt','completion','reasoning','total')})
    print('F6 reported separately. See ratings.tsv for diagnostics.')

if __name__=='__main__':
    runner = sha((root/'ri_lm_001_runner.py').read_bytes())
    check(runner=='6163086247fe3b917a7b688fd8711de82764c7b71d73a143bddb57fbe3279f9a','runner')
    raw = (root/'ri_lm_001_pilot.json').read_bytes()
    check(sha(raw)=='18fb97a1a4c53ed27712f3aad09eee6808444b7aa66f223604eff3a0fee93253','manifest')
    manifest = json.loads(raw)
    check([x['id'] for x in manifest]==[f'F{i}-C{j}-R{k}' for i in range(1,7) for j in range(4) for k in (1,2)],'design')
    for a,b in zip(manifest[::2],manifest[1::2]):
        check(a['messages']==b['messages'],'replicate prompt')
    for i in range(0,48,8):
        a,b,c,d = [manifest[i+j]['messages'] for j in (0,2,4,6)]
        check(b[0]['content'].endswith(a[0]['content']) and a[0]['content']==c[1]['content']+'\n'+c[2]['content'],'claim')
        check(c[:2]==d[:2] and d[2]['content'].startswith(c[2]['content']),'audit')
    check(2*3*5*7*11*13+1==30031==59*509 and 7*11+1==2*3*13 and 2*7+1==3*5,'examples')
    def prime(n):
        return n>=2 and all(n%i for i in range(2,math.isqrt(n)+1))
    check(prime(40**2-40+41) and 40**2+40+41==41**2 and all(prime(n*n+n+41) for n in range(40)),'quadratics')
    data = json.loads((root/'visible.json').read_bytes())
    if len(sys.argv)==2:
        check(validate_zip(sys.argv[1])==(data['rows'],data['answers']), 'export differs')
        print('Private ZIP validated')
    summarize(data['rows'],data['answers'])
