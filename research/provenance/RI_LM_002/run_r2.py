"""RI-LM-002-R2. Fresh operator-started local calibration. Never resume R1."""
from datetime import datetime, timezone
from hashlib import sha256
import http.client
import json
import os
from pathlib import Path
import sys
import time
import zipfile

import pilot

LABEL = 'RI-LM-002-R2'
LIMIT = 8192
TIMEOUT = 1200
R1_SOURCE = 'bd2ba85455f40c0daa71b2f48fcb1d0e34b7eaa50e8f28ac5775458b22770bf3'
ROOT = Path(__file__).resolve().parent
OUT = (ROOT.parent if ROOT.name == 'study' else ROOT) / (LABEL + '-output')
REVIEW = LABEL + '-review.zip'


def inputs():
    if sha256((ROOT/'pilot.py').read_bytes().replace(b'\r\n', b'\n')).hexdigest() != R1_SOURCE:
        raise ValueError('Original pilot source differs from the frozen version.')
    return pilot.frozen()


def request(path, body=None):
    if path == '/api/v1/models' and body is None:
        return pilot.request(path)
    if path != '/v1/chat/completions' or body is None:
        raise ValueError('Unexpected request.')
    c = http.client.HTTPConnection('127.0.0.1', pilot.PORT, timeout=TIMEOUT)
    try:
        c.request('POST', path, json.dumps(body).encode(), {'Content-Type': 'application/json'})
        result = c.getresponse()
        if result.status != 200:
            raise RuntimeError('Local server returned HTTP ' + str(result.status))
        return json.loads(result.read())
    finally:
        c.close()


def count(obj, key):
    n = obj.get(key) if isinstance(obj, dict) else None
    return n if type(n) is int and 0 <= n <= 10000000 else None


def stats(obj):
    usage = obj.get('usage')
    details = usage.get('completion_tokens_details') if isinstance(usage, dict) else None
    return dict(completion_tokens=count(usage, 'completion_tokens'),
                reasoning_tokens=count(details, 'reasoning_tokens'))


def visible_text(obj, meta):
    if obj.get('model') not in (meta['key'], meta['instance']):
        raise ValueError('Unexpected response model.')
    choice = obj['choices'][0]
    if choice.get('finish_reason') == 'length':
        raise ValueError('Truncated (length). No score. Preserve the folder and share only this status.')
    if choice.get('finish_reason') != 'stop':
        raise ValueError('Response did not finish normally.')
    msg = choice['message']
    if msg.get('tool_calls') or msg.get('function_call'):
        raise ValueError('Unexpected tool call.')
    text = msg.get('content')
    if not isinstance(text, str) or not text.strip():
        raise ValueError('No visible text.')
    return text


def run(folder=OUT, send=request):
    trials, key = inputs()
    if folder.exists():
        raise FileExistsError('R2 output already exists. No request sent. Keep the folder intact.')
    print('Checking LM Studio on this computer, port', pilot.PORT, flush=True)
    meta = pilot.preflight(send)
    if meta['context'] != 16384 or meta['quantization'] != 'Q4_K_M':
        raise ValueError('Load Q4_K_M with context 16384 to match the original setting.')
    folder.mkdir(exist_ok=False)
    plan = dict(study=LABEL, model=meta, input_hashes=pilot.PINS, ids=[t['id'] for t in trials],
                runner_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                original_source_sha256_lf=R1_SOURCE, temperature=0, max_tokens=LIMIT,
                timeout_seconds=TIMEOUT, previous_run='R1 incomplete, no responses reused')
    pilot.save(folder/'plan.json', plan)
    print('R2: 24 fresh requests, up to', LIMIT, 'tokens each. Keep LM Studio running.')
    visible, usage = [], []
    with (folder/'private.jsonl').open('x', encoding='utf-8') as log:
        for n, t in enumerate(trials, 1):
            tid = t['id']
            body = dict(pilot.payload(t, meta), max_tokens=LIMIT)
            rec = dict(id=tid, request=body, utc=datetime.now(timezone.utc).isoformat())
            print(f'{n:2d}/24  {tid}  waiting for local model...', flush=True)
            start = time.monotonic()
            info = {}
            try:
                obj = send('/v1/chat/completions', body)
                rec['response'] = obj
                info = stats(obj)
                content = visible_text(obj, meta)
                visible.append(dict(id=tid, content=content))
                usage.append(dict(id=tid, **info))
                rec['status'] = 'received'
            except (Exception, KeyboardInterrupt) as exc:
                rec.update(status='incomplete', error=type(exc).__name__)
                message = str(exc) if type(exc) is ValueError else type(exc).__name__
                raise RuntimeError(f'{tid} incomplete. {message}') from None
            finally:
                rec['seconds'] = round(time.monotonic()-start, 3)
                log.write(json.dumps(rec) + '\n')
                log.flush()
                os.fsync(log.fileno())
                print(tid, rec.get('status', 'unknown'), rec['seconds'], 's, completion tokens:',
                      info.get('completion_tokens'), 'reasoning:', info.get('reasoning_tokens'), flush=True)
    summary, review = pilot.score(trials, key, visible)
    summary.update(study=LABEL, reported_usage=usage)
    pilot.save(folder/'summary.json', summary)
    pilot.save(folder/'review.json', review)
    with zipfile.ZipFile(folder/REVIEW, 'x', zipfile.ZIP_DEFLATED) as z:
        for name in ('summary.json', 'review.json', 'plan.json'):
            z.write(folder/name, name)
    print('R2 choices:', summary['correct_choices'], '/ 24. Explanations need review.')
    print('Review file:', folder.name + '/' + REVIEW)
    return summary


if __name__ == '__main__':
    try:
        if sys.version_info < (3, 9):
            raise RuntimeError('Use Python 3.9 or newer.')
        if sys.argv[1:] == ['--check']:
            inputs()
            print('Pinned source and inputs verified. No model calls.')
        elif sys.argv[1:]:
            raise ValueError('Use START-R2.cmd or --check.')
        else:
            run()
    except (Exception, KeyboardInterrupt) as exc:
        print('Stopped:', type(exc).__name__, str(exc) if type(exc) in
              (FileExistsError, ValueError, RuntimeError) else 'Local check or file operation failed.')
        print('Keep any R2 output. Do not restart a partial run.')
        sys.exit(1)
