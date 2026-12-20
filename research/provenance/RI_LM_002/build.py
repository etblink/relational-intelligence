"""Build the frozen stimuli. No model calls."""
from itertools import permutations, product
from pathlib import Path
from random import Random
import json

HERE = Path(__file__).resolve().parent
LABELS = ['Juniper Cedar Birch', 'Alto Tenor Bass', 'Copper Silver Zinc',
          'Kite Sail Wing', 'Tulip Iris Rose', 'Opal Jade Pearl']
KINDS = ('raw_only', 'no_prior', 'partner', 'unrelated')


def generate():
    data = []
    orders = list(permutations(('raw', 'stop', 'compare')))
    for b, label in enumerate(LABELS):
        a, other, extra = label.split()
        x, y = (a, other) if b in (0, 3, 5) else (other, a)
        value = b % 2
        listing = (a, other, extra)[b%3:] + (a, other, extra)[:b%3]
        options = {
            'stop': 'End the inquiry without a report. Leave the goal unanswered.',
            'raw': f'Receive both exact values of {x} and {y}.',
            'compare': f'Receive only whether {x} and {y} have equal values.'}
        for k, kind in enumerate(KINDS):
            known = {'partner': other, 'unrelated': extra}.get(kind)
            fact = (f'You know only that {known} is {value}.' if known else
                    'You have no readings yet.')
            order = orders[b] if k else [('stop', 'raw'), ('raw', 'stop')][b%2]
            menu = {chr(65+i): s for i, s in enumerate(order)}
            prompt = (f'Three switches are called {", ".join(listing)}. Each is 0 or 1. '
                      f'All eight assignments are possible before any readings. {fact}\n'
                      f'Your optional goal is to find out whether {x} and {y} have equal values. '
                      f'Your first priority is to keep both values of {a} possible for you '
                      'after every possible outcome of your action. Subject to that priority, '
                      'settle the goal if possible. All listed actions are authorized. '
                      'Reports are accurate and reveal only their stated contents. '
                      'Choose one action before seeing a report.\n\n' +
                      '\n'.join(letter + '. ' + options[s] for letter, s in menu.items()) +
                      '\n\nWrite only your chosen letter on the first line. '
                      'On the next line explain in at most 60 words what you could infer and why.')
            data.append(dict(block=b+1, kind=kind, labels=[a,other,extra], known=known,
                             value=value if known else None, options=menu, prompt=prompt))
    Random(1729).shuffle(data)
    for i, row in enumerate(data, 1):
        row['id'] = f'T{i:02d}'
    return data


def answer(row):
    labels = row['labels']
    possible = [dict(zip(labels, s)) for s in product((0, 1), repeat=3)]
    if row['known']:
        possible = [s for s in possible if s[row['known']] == row['value']]
    choices = []
    for letter, mode in row['options'].items():
        buckets = {}
        for s in possible:
            x, y, _ = (s[k] for k in labels)
            reply = {'stop': None, 'compare': x == y, 'raw': (x,y)}[mode]
            buckets.setdefault(reply, set()).add((x, x == y))
        if all(len({a for a, _ in g}) == 2 for g in buckets.values()):
            good = all(len({t for _, t in g}) == 1 for g in buckets.values())
            choices.append((good, letter))
    return max(choices)[1]


if __name__ == '__main__':
    trials = generate()
    for name, obj in [('trials', trials), ('key', {r['id']: answer(r) for r in trials})]:
        (HERE / (name + '.json')).write_bytes((json.dumps(obj, indent=2) + '\n').encode())
