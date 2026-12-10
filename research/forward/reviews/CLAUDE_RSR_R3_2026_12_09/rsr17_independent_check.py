#!/usr/bin/env python3
"""Independent check of RSR-17 (pin ddcaf1f). Written from the specification's prose only;
no repository code was used (none exists for RSR-17). Standard library only.
Reproduces every number quoted in RSR_17_adversarial_review_R3.md."""
import itertools

KS = ["SENDER", "RECIPIENT", "FIXED_P0", "FIXED_P1"]
H = [(k, s, d) for k in KS for s in (0, 1) for d in (0, 1)]
CTX = [(0, 1), (1, 0)]
UV = list(itertools.product((0, 1), repeat=2))
SD = [(s, d) for s in (0, 1) for d in (0, 1)]

def val(k, c):
    i, j = c
    return {"SENDER": i, "RECIPIENT": j, "FIXED_P0": 0, "FIXED_P1": 1}[k]

def run(s, d, uv, a_prev=0, delay=1):
    out, hist = [], [a_prev] * delay
    for (u, v) in uv:
        a = u
        b = v ^ (d & hist[-delay])
        x = [None, None]; x[s] = a; x[1 - s] = b
        out.append((a, b, tuple(x))); hist.append(a)
    return out

def logobs(s, d, seq, delay=1):
    return tuple(t[2] for t in run(s, d, seq, delay=delay))

def filt(S, recs):
    for r in recs:
        if r[0] == "cal":
            S = [h for h in S if val(h[0], r[1]) == r[2]]
        else:
            S = [h for h in S if run(h[1], h[2], r[1])[r[2]][2] == r[3]]
    return S

pre = [(0, 0), (1, 0), (0, 0)]
C0 = ("cal", (0, 1), 0); C1 = ("cal", (1, 0), 1)
E0 = ("log", pre, 0, (0, 0)); E1 = ("log", pre, 1, (0, 1)); E2 = ("log", pre, 2, (1, 0))
ref_send = lambda h: val(h[0], (h[1], 1 - h[1]))
ref_recv = lambda h: val(h[0], (1 - h[1], h[1]))
refs = lambda S: (sorted({ref_send(h) for h in S}), sorted({ref_recv(h) for h in S}))

print("== 1. Trace ==")
S = H[:]; counts = [len(S)]
for r in (C0, C1, E0, E1, E2):
    S = filt(S, [r]); counts.append(len(S))
print("worlds", len(H), "counts", counts, "final", S, "refs(SEND,RECV)", refs(S))
h = S[0]
print("tick3 (1,1):", run(h[1], h[2], [(1, 1)], 0)[0][2], " tick3 (0,1):", run(h[1], h[2], [(0, 1)], 0)[0][2])
print("tick4 (0,1) a_prev=1 baseline:", run(h[1], h[2], [(0, 1)], 1)[0][2], " d:=0:", run(h[1], 0, [(0, 1)], 1)[0][2])
print("tick4 (1,1) a_prev=1 baseline:", run(h[1], h[2], [(1, 1)], 1)[0][2],
      " s swapped:", run(1 - h[1], h[2], [(1, 1)], 1)[0][2], " SEND ref after swap:", ref_send((h[0], 1 - h[1], h[2])))
for name, recs in (("withdraw C1", [C0, E0, E1, E2]), ("restore C1 withdraw E2", [C0, C1, E0, E1]), ("withdraw E1,E2", [C0, C1, E0])):
    S2 = filt(H[:], recs); print(name, S2, refs(S2))
print("tick4 (0,1) a_prev=1 logs after 'restore C1 withdraw E2':",
      sorted({run(x[1], x[2], [(0, 1)], 1)[0][2] for x in filt(H[:], [C0, C1, E0, E1])}))
print("E0=(1,1) incompatible:", not filt(H[:], [("log", pre, 0, (1, 1))]), "| E2 alone leaves", len(filt(H[:], [E2])), "worlds")

print("== 2. Calibration vs context space (R3-01) ==")
tab = {k: tuple(val(k, c) for c in CTX) for k in KS}
print("contexts", len(CTX), tab, "all functions:", set(tab.values()) == set(itertools.product((0, 1), repeat=2)))
for c, o in itertools.product(range(2), (0, 1)):
    Sk = [k for k in KS if tab[k][c] == o]
    print(f" measured ctx{c}={o}: unmeasured value possibilities", sorted({tab[k][1 - c] for k in Sk}))

print("== 3. Product structure (R3-02) ==")
seqs = [q for n in range(1, 6) for q in itertools.product(UV, repeat=n)]
nf = nonprod = 0
for seq in seqs:
    fib = {}
    for s, d in SD: fib.setdefault(logobs(s, d, seq), []).append((s, d))
    for F in fib.values():
        nf += 1
        if set(F) != set(itertools.product({x[0] for x in F}, {x[1] for x in F})): nonprod += 1
print("(s,d) fibers", nf, "non-product", nonprod)
cal_opts = [None] + [(ci, o) for ci in (0, 1) for o in (0, 1)]
n = bad = 0
for c1 in cal_opts:
    for c2 in cal_opts:
        Sk = [k for k in KS if all(c is None or tab[k][c[0]] == c[1] for c in (c1, c2))]
        if not Sk: continue
        for seq in seqs[:300]:
            fib = {}
            for s, d in SD: fib.setdefault(logobs(s, d, seq), []).append((s, d))
            for F in fib.values():
                n += 1
                joint = [(k, s, d) for k in Sk for (s, d) in F]
                marg = [(k, s, d) for k in Sk for s in {x[0] for x in F} for d in {x[1] for x in F}]
                if sorted({ref_send(x) for x in joint}) != sorted({ref_send(x) for x in marg}): bad += 1
print("evidence states", n, "joint-vs-marginal reference mismatches", bad)
from collections import Counter
cnt = Counter()
for m in range(1, 16):
    Sk = [KS[i] for i in range(4) if m >> i & 1]
    for Ss in ([0], [1], [0, 1]):
        if len({val(k, (s, 1 - s)) for k in Sk for s in Ss}) == 1:
            cnt[("k unresolved" if len(Sk) > 1 else "k resolved", "s unresolved" if len(Ss) > 1 else "s resolved")] += 1
print("singleton SEND reference by resolution:", dict(cnt))

print("== 4. s identification, echo, receipts (R3-03, R3-04, R3-06) ==")
ok = True
for d in (0, 1):
    for s in (0, 1):
        for seq in seqs:
            for (a, b, x) in run(s, d, seq):
                if a != b: ok &= ([i for i in (0, 1) if x[i] == a] == [s])
print("any a!=b tick identifies s regardless of d:", ok)
two = [q for q in itertools.product(UV, repeat=2) if len({logobs(s, d, q) for s, d in SD}) == 4]
one = [q for q in itertools.product(UV, repeat=1) if len({logobs(s, d, q) for s, d in SD}) == 4]
print("length-1 prefixes identifying (s,d):", len(one), "| length-2:", len(two), "of 16")
print("local receipt b_2=1 alone leaves (s,d):", [(s, d) for s, d in SD if run(s, d, pre)[2][1] == 1])

print("== 5. Delay-2 misspecification (R3-10) ==")
tot = emp = cont = excl = single = wrong_s = 0
for seq in seqs:
    for s in (0, 1):
        tot += 1
        obs = logobs(s, 1, seq, delay=2)
        fit = [(a, b) for a, b in SD if logobs(a, b, seq) == obs]
        if not fit: emp += 1
        elif (s, 1) in fit: cont += 1
        else:
            excl += 1; single += (len(fit) == 1); wrong_s += all(a != s for a, _ in fit)
print(f"cases {tot}: empty {emp}, contains truth {cont}, excludes truth {excl} (singleton {single}); every-survivor-wrong-s {wrong_s}")

print("== 6. Branch bookkeeping (R3-12) ==")
for nm, prev in (("branch1 a_3=1", 1), ("branch2 a_3=0", 0)):
    o = {d: run(1, d, [(0, 0)], prev)[0][2] for d in (0, 1)}
    print(nm, "tick4 (0,0) logs by d:", o, "discriminates d:", o[0] != o[1])
