"""Local-only RI-LM-001 runner. Python 3.9+, standard library only."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import random
import time
import urllib.request

URL = 'http://127.0.0.1:1235/v1/chat/completions'
MODEL = 'qwen/qwen4-35b-a3b'


def run(trials, output, seed, max_tokens):
    ids = [t['id'] for t in trials]
    if not trials or len(set(ids)) != len(ids):
        raise ValueError('Trial IDs must be unique and nonempty')
    for t in trials:
        if not t['messages'] or any(m['role'] not in ('system', 'user', 'assistant') or not isinstance(m['content'], str) for m in t['messages']):
            raise ValueError('Invalid messages')
    ordered = list(trials)
    random.Random(seed).shuffle(ordered)
    output.mkdir(parents=True, exist_ok=False)
    plan = dict(seed=seed, model=MODEL, url=URL, max_tokens=max_tokens, temperature=0, trials=ordered, runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (output / 'plan.json').write_text(json.dumps(plan, indent=2), encoding='utf-8')
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    for i, trial in enumerate(ordered):
        payload = dict(model=MODEL, messages=trial['messages'], temperature=0, max_tokens=max_tokens, stream=False)
        record = dict(index=i, trial_id=trial['id'], request=payload, started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        start = time.monotonic()
        try:
            req = urllib.request.Request(URL, json.dumps(payload).encode(), {'Content-Type':'application/json'})
            with opener.open(req, timeout=300) as response:
                record['response'] = json.load(response)
            choice = record['response']['choices'][0]
            record['status'] = 'ok' if choice['finish_reason'] == 'stop' and isinstance(choice['message']['content'], str) and choice['message']['content'].strip() else 'incomplete'
        except Exception as exc:
            record.update(status='error', error=str(exc))
        record['elapsed_seconds'] = time.monotonic() - start
        with (output / 'results.jsonl').open('a', encoding='utf-8') as f:
            f.write(json.dumps(record, ensure_ascii=True) + '\n')
            f.flush()
            os.fsync(f.fileno())
        print(f"{i+1}/{len(ordered)} {trial['id']}: {record['status']}", flush=True)
        if record['status'] != 'ok':
            raise SystemExit('Stopped after recording unsuccessful request; do not silently retry.')


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--output', required=True, type=Path)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--smoke', action='store_true')
    g.add_argument('--manifest', type=Path)
    p.add_argument('--seed', type=int, default=1729)
    p.add_argument('--max-tokens', type=int, default=2048)
    a = p.parse_args()
    trials = [dict(id='smoke-arithmetic', messages=[dict(role='user', content='What is 17 multiplied by 19? Respond with only the answer.')])] if a.smoke else json.loads(a.manifest.read_text(encoding='utf-8'))
    run(trials, a.output, a.seed, a.max_tokens)
