"""Generate the fixed-list calibration task and test its scoring contract."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import writer as w


def task():
    # Collapse identical constraints and remove supersets. Covering a subset
    # necessarily covers every superset. Retain the original question names.
    candidates = list(w.cuts)
    clauses = {sum(1 << j for j, cut in enumerate(candidates) if cut >> k & 1)
               for k in range(len(w.pairs))}
    keep = sorted(x for x in clauses if not any(x != y and x & y == y for y in clauses))
    assert all(any(x & y == y for y in keep) for x in clauses)
    names = [w.names[w.cuts[m]] for m in candidates]
    lines = [' '.join(name for j, name in enumerate(names) if x >> j & 1) for x in keep]
    text = """Choose one fixed checklist of at most ten different questions for an archive.
Each line below represents a distinction that must survive in memory. Choosing
any one question from a line preserves that distinction. A question can cover
several lines. Cover every line. Each space-separated item is one exact name.
Return only a JSON array of distinct strings from the menu. No explanation.

Menu
""" + ' '.join(names) + '\n\nRequired distinctions\n' + '\n'.join(lines) + '\n'
    # Compare the simplified task to the original pair mask on every subset.
    counts = [0] * (len(names) + 1)
    for selected in range(1 << len(names)):
        mask = 0
        for j, cut in enumerate(candidates):
            if selected >> j & 1:
                mask |= cut
        exact = mask == w.all_pairs
        assert exact == all(selected & clause for clause in keep)
        counts[selected.bit_count()] += int(exact)
    return text, counts


def smoke():
    text, counts = task()
    given = json.loads(Path(__file__).with_name('results.json').read_text())
    assert given['complete_by_size'] == counts
    good = given['fixed']['questions']
    with TemporaryDirectory() as tmp:
        f = Path(tmp)/'selection.json'

        def submit(raw):
            f.write_text(raw, encoding='utf-8')
            return w.evaluate(f, 10)

        assert submit(json.dumps(good)) == given['fixed']
        assert submit(json.dumps(good[::-1]))['open_cells'] == 0
        assert submit('[]') == given['initial']
        for q in good:
            row = submit(json.dumps([s for s in good if s != q]))
            assert row['open_cells'] and row['witness']
        invalid = ['not JSON', '{}', '["unknown"]', '[1]', '[null]', '[[]]',
                   json.dumps(good[:1] * 2), json.dumps(w.names[:11])]
        invalid.append(json.dumps(['keep/0123/R/P']))
        for raw in invalid:
            try:
                submit(raw)
            except ValueError:
                continue
            raise AssertionError(raw)
    return text


if __name__ == '__main__':
    print(smoke(), end='')
