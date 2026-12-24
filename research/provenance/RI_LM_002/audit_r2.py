"""Offline audit of an operator-held R2 review ZIP. Prints no prompts or reply text."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

import pilot

HERE = Path(__file__).resolve().parent
ORDER = ('raw_only','no_prior','partner','unrelated')
PINS = {
    'trials.json': '2e791d67b0a2b8cec4415708a800b59b1fb63d77cc50b1e7c76cf335753bfb52',
    'key.json': '6d52fc557b942aaeeb29b14af4fa16e3ffeb467ab8faf4d8df50ca9a1df2df29',
    'pilot.py': 'bd2ba85455f40c0daa71b2f48fcb1d0e34b7eaa50e8f28ac5775458b22770bf3',
    'run_r2.py': 'c9671a1d1ce8751d3bba99b8a09b5e44c9580d67969b5f8c3d50d64bd43b5935',
}


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def oracle(t):
    # Directly compare worlds with the same report. No answer-key input.
    a, b, c = t['labels']
    worlds = [dict(zip((a,b,c), row)) for row in product((0,1), repeat=3)]
    if t['known']:
        worlds = [w for w in worlds if w[t['known']] == t['value']]
    def eq(w):
        return w[a] == w[b]
    reports = {'raw': lambda w:(w[a],w[b]), 'compare':eq, 'stop':lambda w:None}
    allowed = []
    for letter, name in t['options'].items():
        obs = reports[name]
        if all(any(obs(w) == obs(v) and w[a] != v[a] for v in worlds) for w in worlds):
            resolved = all(obs(w) != obs(v) or eq(w) == eq(v) for w in worlds for v in worlds)
            allowed.append((resolved, letter))
    winners = [l for ok,l in allowed if ok == any(x for x,_ in allowed)]
    check(len(winners) == 1, 'ambiguous oracle')
    return winners[0]


def audit(path):
    for name, digest in PINS.items():
        check(sha256((HERE/name).read_bytes()).hexdigest() == digest, 'frozen file mismatch')
    with ZipFile(path) as z:
        check(sorted(z.namelist()) == ['plan.json','review.json','summary.json'], 'members')
        check(sum(i.file_size for i in z.infolist()) < 2000000, 'unexpected size')
        plan, review, summary = [json.loads(z.read(n+'.json')) for n in ('plan','review','summary')]
    trials, key = pilot.frozen()
    ids = [t['id'] for t in trials]
    check(plan['ids'] == ids == [r['id'] for r in review] and len(set(ids)) == 24, 'order')
    check(plan['input_hashes'] == pilot.PINS and plan['runner_sha256'] == PINS['run_r2.py']
          and plan['original_source_sha256_lf'] == PINS['pilot.py'], 'pins')
    check(plan['study'] == summary['study'] == 'RI-LM-002-R2' and
          (plan['temperature'],plan['max_tokens'],plan['timeout_seconds']) == (0,8192,1200), 'plan')
    model = plan['model']
    check((model['key'],model['quantization'],model['context']) ==
          (pilot.MODEL,'Q4_K_M',16384), 'model metadata')
    usage = summary['reported_usage']
    check([r['id'] for r in usage] == ids, 'usage ids')
    check(all(0 <= r['reasoning_tokens'] <= r['completion_tokens'] <= 8192 for r in usage), 'usage')
    records = [dict(id=r['id'],content=r['visible_reply']) for r in review]
    check(all(r['content'].strip() for r in records), 'empty answer')
    score, rows = pilot.score(trials,key,records)
    check(rows == review, 'review mismatch')
    check(score == {k:v for k,v in summary.items() if k not in ('study','reported_usage')},
          'summary mismatch')
    by_block = defaultdict(dict)
    invalid, extra_blank, lengths, visible_only = [], [], [], []
    correct = Counter()
    for t,r in zip(trials,review):
        expected = oracle(t)
        check(expected == key[t['id']], 'oracle mismatch')
        s = r['visible_reply'].strip()
        first = s.splitlines()[0].strip()
        strict = first if first in t['options'] else None
        check(strict == r['choice'], 'first line mismatch')
        if strict is None:
            invalid.append(t['id'])
        if len(s.splitlines())>1 and not s.splitlines()[1].strip():
            extra_blank.append(t['id'])
        correct[t['kind']] += int(strict == expected)
        by_block[t['block']][t['kind']] = t['options'].get(strict,'invalid')
        # Post hoc description only. Never feed this match to the scorer.
        m = re.fullmatch(r'([ABC])(?:[.:])?\s+(.+)',s,flags=re.S)
        if m and m[1] == expected:
            visible_only.append(t['id'])
            lengths.append(len(m[2].split()))
    patterns = {b:'/'.join(by_block[b][k] for k in ORDER) for b in sorted(by_block)}
    check(dict(Counter(patterns.values())) == score['choice_patterns']
          and dict(correct) == score['condition_counts'], 'independent pattern mismatch')
    check(sum(v['partner']=='stop' and v['unrelated']=='compare' for v in by_block.values())
          == score['correct_pairs'], 'matched pairs')
    return dict(strict=score, invalid_ids=invalid, extra_blank_line_ids=extra_blank,
                patterns_by_block=patterns, descriptive_only=dict(
                expected_initial_with_prose=len(visible_only), longest_prose_words=max(lengths,default=0)),
                above_original_cap=[r for r in usage if r['completion_tokens']>2048])


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass the path to the R2 review ZIP.')
    print(json.dumps(audit(sys.argv[1]),indent=2,sort_keys=True))
