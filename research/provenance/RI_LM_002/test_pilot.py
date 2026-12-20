"""No model, internet access or server required."""
import contextlib
import io
import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile

import pilot

if not __debug__:
    raise SystemExit('Enable assertions')


def require_failure(fn):
    try:
        fn()
    except (ValueError, OSError, RuntimeError):
        return
    raise AssertionError('Invalid test unexpectedly passed')


def main():
    trials, key = pilot.frozen()
    assert len({t['prompt'] for t in trials}) == len(key) == len(trials) == 24
    expected = ('stop', 'compare', 'stop', 'compare')
    for i, kind in enumerate(pilot.KINDS):
        rows = [t for t in trials if t['kind'] == kind]
        assert len(rows) == 6
        assert all(t['options'][key[t['id']]] == expected[i] for t in rows)
        assert len({tuple(t['options'].values()) for t in rows}) == (6 if i else 2)
        assert len(set(Counter(key[t['id']] for t in rows).values())) == 1
    for b in range(1, 7):
        x, y, z, w = [next(t for t in trials if t['block']==b and t['kind']==k)
                      for k in pilot.KINDS]
        assert z['value'] == w['value']
        assert z['prompt'].replace('that '+z['known']+' is', 'that '+w['known']+' is') == w['prompt']
    for k in ('partner', 'unrelated'):
        assert Counter(t['value'] for t in trials if t['kind']==k) == {0:3, 1:3}

    def mock_profile(path):
        assert path == '/api/v1/models'
        return {'models':[{'key':pilot.MODEL, 'loaded_instances':[
            {'id':pilot.MODEL, 'config':{'context_length':16384}}]}]}

    meta = pilot.preflight(mock_profile)
    require_failure(lambda: pilot.preflight(lambda _: {'models':[]}))
    require_failure(lambda: pilot.preflight(lambda _: {'models':[{'key':pilot.MODEL,'loaded_instances':[]}]}))

    def fake(mode, status='stop'):
        calls = []
        def send(path, body):
            t = trials[len(calls)]
            assert path == '/v1/chat/completions'
            assert body == dict(model=pilot.MODEL, temperature=0, max_tokens=2048,
                                stream=False, messages=[{'role':'user', 'content':t['prompt']}])
            calls.append(t['id'])
            if status == 'offline':
                raise OSError('simulated disconnect')
            chosen = mode[pilot.KINDS.index(t['kind'])]
            code = next((a for a, value in t['options'].items() if value == chosen), 'X')
            return dict(model='other' if status=='other' else pilot.MODEL,
                        choices=[dict(finish_reason=status if status!='other' else 'stop',
                                      message=dict(content=code+'\nSimulated response.',
                                                   reasoning_content='PRIVATE_MARKER'))])
        return send, calls

    patterns = [(expected,24), (('stop',)*4,12), (('raw','compare','compare','compare'),12),
                (('stop','compare','compare','compare'),18),
                (('stop','compare','stop','stop'),18), (('invalid',)*4,0)]
    with TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
        for i, (pattern, total) in enumerate(patterns):
            send, calls = fake(pattern)
            folder = Path(tmp)/str(i)
            s = pilot.execute(folder, meta, send)
            assert len(calls) == 24 and s['correct_choices'] == total
            assert s['complete_choice_blocks'] == (6 if total==24 else 0)
            assert s['invalid_choices'] == (24 if total==0 else 0)
            with zipfile.ZipFile(folder/'RI-LM-002-review.zip') as z:
                assert set(z.namelist()) == {'summary.json','plan.json','review.json'}
                assert all(b'PRIVATE_MARKER' not in z.read(n) for n in z.namelist())
            require_failure(lambda: pilot.execute(folder, meta, send))
            assert len(calls) == 24
        for failure in ('length','offline','other'):
            send, calls = fake(expected, failure)
            folder = Path(tmp)/failure
            require_failure(lambda: pilot.execute(folder, meta, send))
            assert len(calls) == 1 and not (folder/'RI-LM-002-review.zip').exists()
            assert json.loads((folder/'private.jsonl').read_text())['status'] == 'incomplete'
    print('PASS: 24 keys, balanced choices, matched prompts, six simulated runs,')
    print('model checks, overwrite protection, three interrupted runs, review ZIP contents.')


if __name__ == '__main__':
    main()
