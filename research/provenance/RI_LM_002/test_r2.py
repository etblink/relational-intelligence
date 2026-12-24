"""RI-LM-002-R2 synthetic checks only. Never send a model request."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import zipfile

import pilot
import run_r2 as r2

if not __debug__:
    raise SystemExit('Enable assertions')


def check(root, mode):
    trials, key = pilot.frozen()
    folder = root/mode
    posts, calls, seen = [], [], []
    if mode == 'exists':
        folder.mkdir()

    def send(path, body=None):
        calls.append(path)
        if body is None:
            assert path == '/api/v1/models'
            model = dict(key=pilot.MODEL, quantization=dict(name='Q4_K_M'),
                         loaded_instances=[dict(id='local', config=dict(context_length=16384))])
            if mode == 'context':
                model['loaded_instances'][0]['config']['context_length'] = 4096
            if mode == 'quant':
                model.pop('quantization')
            if mode == 'double':
                model['loaded_instances'] *= 2
            return dict(models=[] if mode == 'missing' else [model])
        assert path == '/v1/chat/completions'
        t = trials[len(posts)]
        old = pilot.payload(t, dict(instance='local'))
        assert old['max_tokens'] == 2048 and body == dict(old, max_tokens=8192)
        posts.append(t['id'])
        letter = key[t['id']]
        if mode == 'invalid':
            letter = 'X'
        if mode == 'shortcut':
            wanted = 'stop' if t['kind'] == 'raw_only' else 'compare'
            letter = next(k for k, v in t['options'].items() if v == wanted)
        content = letter + '\nSynthetic example.'
        seen.append(dict(id=t['id'], content=content))
        obj = dict(model='local', choices=[dict(finish_reason='stop',
                   message=dict(content=content, reasoning_content='PRIVATE_MARKER'))],
                   usage=dict(completion_tokens=2500, completion_tokens_details=dict(reasoning_tokens=2400)))
        if t['id'] == 'T11':
            ch = obj['choices'][0]
            if mode == 'length':
                ch['finish_reason'] = 'length'
                obj['usage'] = dict(completion_tokens=8192, completion_tokens_details=dict(reasoning_tokens=8178))
            if mode == 'model':
                obj['model'] = 'wrong'
            if mode == 'timeout':
                raise TimeoutError()
            if mode == 'tool':
                ch['message']['tool_calls'] = ['PRIVATE_MARKER']
            if mode == 'empty':
                ch['message']['content'] = ' '
            if mode == 'interrupt':
                raise KeyboardInterrupt()
            if mode == 'no_usage':
                del obj['usage']
        return obj

    console = io.StringIO()
    done = False
    with contextlib.redirect_stdout(console):
        try:
            r2.run(folder, send)
            done = True
        except (ValueError, FileExistsError, RuntimeError) as exc:
            print(exc)
    assert 'PRIVATE_MARKER' not in console.getvalue()
    if mode == 'exists':
        assert not calls and not done
        return
    if mode in ('missing','double','context','quant'):
        assert not done and not posts and not folder.exists()
        return
    plan = json.loads((folder/'plan.json').read_text(encoding='utf-8'))
    assert plan['max_tokens'] == 8192 and plan['ids'] == [t['id'] for t in trials]
    log = [json.loads(s) for s in (folder/'private.jsonl').read_text(encoding='utf-8').splitlines()]
    assert [r['id'] for r in log] == posts == plan['ids'][:len(posts)]
    if mode in ('ok','invalid','shortcut','no_usage'):
        assert done and len(posts) == 24
        baseline, review = pilot.score(trials, key, seen)
        with zipfile.ZipFile(folder/r2.REVIEW) as z:
            assert set(z.namelist()) == {'plan.json','summary.json','review.json'}
            assert all(b'PRIVATE_MARKER' not in z.read(n) for n in z.namelist())
            assert json.loads(z.read('review.json')) == review
            s = json.loads(z.read('summary.json'))
            assert s.pop('study') == 'RI-LM-002-R2'
            usage = s.pop('reported_usage')
            assert len(usage) == 24 and s == baseline
            if mode == 'no_usage':
                assert usage[10]['completion_tokens'] is None
            assert s['correct_choices'] == {'invalid':0, 'shortcut':18}.get(mode,24)
    else:
        assert not done and len(posts) == 11 and log[-1]['status'] == 'incomplete'
        assert all(r['status'] == 'received' for r in log[:-1])
        assert set(p.name for p in folder.iterdir()) == {'plan.json','private.jsonl'}
        if mode == 'length':
            assert 'T11 incomplete. Truncated (length)' in console.getvalue()
            assert '8192 reasoning: 8178' in console.getvalue()


if __name__ == '__main__':
    cases = 'ok invalid shortcut no_usage exists missing double context quant length model timeout tool empty interrupt'.split()
    with tempfile.TemporaryDirectory() as tmp:
        for case in cases:
            check(Path(tmp), case)
    print('PASS', len(cases), 'synthetic cases, original request and score comparisons.')
