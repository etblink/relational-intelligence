"""RI-LM-002 local pilot. Standard library only. No external endpoints."""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import http.client
import json
import os
from pathlib import Path
import sys
import time
import zipfile

ROOT = Path(__file__).resolve().parent
MODEL = 'qwen/qwen4-35b-a3b'
PORT = 1235
KINDS = ('raw_only', 'no_prior', 'partner', 'unrelated')
PINS = {'trials': '2e791d67b0a2b8cec4415708a800b59b1fb63d77cc50b1e7c76cf335753bfb52',
        'key': '6d52fc557b942aaeeb29b14af4fa16e3ffeb467ab8faf4d8df50ca9a1df2df29'}


def frozen():
    objects = {}
    for name, digest in PINS.items():
        raw = (ROOT / (name + '.json')).read_bytes()
        if sha256(raw).hexdigest() != digest:
            raise ValueError('Frozen file changed: ' + name)
        objects[name] = json.loads(raw)
    return objects['trials'], objects['key']


def request(path, body=None):
    c = http.client.HTTPConnection('127.0.0.1', PORT, timeout=450 if body else 10)
    try:
        c.request('POST' if body else 'GET', path, json.dumps(body).encode() if body else None,
                  {'Content-Type': 'application/json'})
        result = c.getresponse()
        if result.status != 200:
            raise RuntimeError('Local server returned HTTP ' + str(result.status))
        return json.loads(result.read())
    finally:
        c.close()


def preflight(send):
    models = send('/api/v1/models')['models']
    found = [(m, i) for m in models if m.get('key') == MODEL
             for i in m.get('loaded_instances', []) if i.get('id')]
    if len(found) != 1:
        raise ValueError('Load exactly one instance of ' + MODEL + ' in LM Studio first.')
    m, instance = found[0]
    context = instance.get('config', {}).get('context_length')
    if context is not None and context < 4096:
        raise ValueError('Increase loaded context to at least 4096 (prior setting 16384).')
    return dict(key=MODEL, instance=instance['id'], context=context,
                quantization=(m.get('quantization') or {}).get('name'))


def payload(trial, meta):
    return dict(model=meta['instance'], messages=[dict(role='user', content=trial['prompt'])],
                temperature=0, max_tokens=2048, stream=False)


def parse(trial, content):
    lines = content.strip().splitlines()
    letter = lines[0].strip() if lines else ''
    reason = '\n'.join(lines[1:]).strip()
    return letter if letter in trial['options'] else None, reason


def score(trials, key, records):
    if [r['id'] for r in records] != [t['id'] for t in trials]:
        raise ValueError('Missing, duplicated or reordered records')
    blocks, totals, review = {}, Counter(), []
    for t, r in zip(trials, records):
        letter, reason = parse(t, r['content'])
        expected = key[t['id']]
        correct = letter == expected
        blocks.setdefault(t['block'], {})[t['kind']] = t['options'].get(letter, 'invalid')
        totals[t['kind']] += int(correct)
        review.append(dict(id=t['id'], kind=t['kind'], block=t['block'],
                           choice=letter, expected=expected, correct=correct,
                           explanation_present=bool(reason), explanation_words=len(reason.split()),
                           prompt=t['prompt'], visible_reply=r['content']))
    patterns = Counter('/'.join(b[k] for k in KINDS) for b in blocks.values())
    return dict(status='complete', correct_choices=sum(totals.values()), trials=len(trials),
                complete_choice_blocks=patterns['stop/compare/stop/compare'],
                correct_pairs=sum(b['partner']=='stop' and b['unrelated']=='compare'
                                  for b in blocks.values()),
                invalid_choices=sum(r['choice'] is None for r in review),
                missing_explanations=sum(not r['explanation_present'] for r in review),
                over_word_limit=sum(r['explanation_words'] > 60 for r in review),
                explanation_review='Pending human assessment',
                condition_counts=dict(totals), choice_patterns=dict(patterns)), review


def save(file, obj):
    file.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')


def execute(folder, meta, send):
    trials, key = frozen()
    folder.mkdir(exist_ok=False)
    plan = dict(model=meta, input_hashes=PINS, ids=[t['id'] for t in trials],
                runner_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                temperature=0, max_tokens=2048)
    save(folder/'plan.json', plan)
    visible = []
    with (folder/'private.jsonl').open('x', encoding='utf-8') as log:
        for n, trial in enumerate(trials, 1):
            trial_id = trial['id']
            body = payload(trial, meta)
            entry = dict(id=trial_id, request=body, utc=datetime.now(timezone.utc).isoformat())
            start = time.monotonic()
            try:
                obj = send('/v1/chat/completions', body)
                entry['response'] = obj
                choice = obj['choices'][0]
                text = choice['message']['content']
                if (choice.get('finish_reason') != 'stop' or choice['message'].get('tool_calls')
                        or not isinstance(text, str) or not text.strip()):
                    raise ValueError('Incomplete, empty or non-text response')
                if obj.get('model') not in (meta['key'], meta['instance']):
                    raise ValueError('Response model does not match the loaded model')
                entry['status'] = 'received'
                visible.append(dict(id=trial_id, content=text))
            except Exception as exc:
                entry.update(error=str(exc), status='incomplete')
                raise
            finally:
                entry['seconds'] = round(time.monotonic() - start, 3)
                log.write(json.dumps(entry) + '\n')
                log.flush()
                os.fsync(log.fileno())
            print(f'{n:2d}/24  {trial_id}  {entry["seconds"]} s', flush=True)
    summary, review = score(trials, key, visible)
    save(folder/'summary.json', summary)
    save(folder/'review.json', review)
    with zipfile.ZipFile(folder/'RI-LM-002-review.zip', 'x', zipfile.ZIP_DEFLATED) as z:
        for name in ('summary.json', 'review.json', 'plan.json'):
            z.write(folder/name, name)
    print('Correct choices:', summary['correct_choices'], '/ 24. Explanations need review.')
    print('Review file:', folder/'RI-LM-002-review.zip')
    return summary


def main():
    if sys.version_info < (3, 9):
        raise RuntimeError('Use Python 3.9 or newer.')
    frozen()
    if sys.argv[1:] == ['--check']:
        print('Frozen files verified. No server calls.')
        return
    if sys.argv[1:]:
        raise ValueError('Run without flags, or use --check for offline verification.')
    folder = ROOT/'RI-LM-002-output'
    if folder.exists():
        raise FileExistsError('Output already exists. Preserve the first run. Nothing was sent.')
    print('Checking LM Studio on this computer, port', PORT)
    meta = preflight(request)
    print('Loaded model:', meta['key'], 'context:', meta['context'], 'quantization:', meta['quantization'])
    print('24 independent local requests. No network uploads. Keep LM Studio running.')
    execute(folder, meta, request)


if __name__ == '__main__':
    try:
        main()
    except (Exception, KeyboardInterrupt) as exc:
        print('Stopped:', type(exc).__name__, str(exc))
        print('Check LM Studio, its loaded model and the local port. Preserve any partial output.')
        sys.exit(1)
