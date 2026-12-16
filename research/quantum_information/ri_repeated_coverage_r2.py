"""R2 sensitivity: rebuild only for structural changes; reuse R1 exact routines."""
import json, statistics, tracemalloc
from time import perf_counter
from ri_repeated_coverage import SEEDS, stream, run, build, verify


def event_aware(data, check=False):
    initial, events = data
    b = build(initial, 8)
    ops = 0
    slots, bits, out = b.size(), b.bits(), []
    for op, arg, n, M, T in events:
        if op in ('add', 'drop', 'replace', 'expand'):
            ops += b.ops
            b = build(M, n)
        certs = [b.cert(t) for t in T]
        if check:
            verify(b, M, n, T, certs)
        out.append([ok for ok, _ in certs])
        slots, bits = max(slots, b.size()), max(bits, b.bits())
    return dict(out=out, ops=ops+b.ops, slots=slots, bits=bits)


def dynamic(data, check=False):
    return run(data, True, check)


def main():
    methods = {'event_aware': event_aware, 'dynamic': dynamic}
    results = []
    for seed in SEEDS:
        data = stream(seed)
        a, b = (fn(data, True) for fn in methods.values())
        assert a['out'] == b['out']
        assert a['out'] == run(data, False)['out']
        times = {k: [] for k in methods}
        for rep in range(5):
            order = list(methods) if rep % 2 == 0 else list(reversed(methods))
            for mode in order:
                start = perf_counter()
                methods[mode](data)
                times[mode].append(perf_counter()-start)
        stats = {}
        for (mode, fn), record in zip(methods.items(), (a, b)):
            tracemalloc.start()
            fn(data)
            peak = tracemalloc.get_traced_memory()[1]
            tracemalloc.stop()
            stats[mode] = {k: v for k, v in record.items() if k != 'out'} | {'median_s': statistics.median(times[mode]), 'peak_bytes': peak, 'times_s': times[mode]}
        results.append({'seed': seed, 'events': len(data[1]), 'decisions': sum(map(len, a['out'])), **stats})
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
