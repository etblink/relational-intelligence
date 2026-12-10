"""Independent brute-force checks of mathematical claims in RSR-0..RSR-5.

Everything here is finite and exhaustive or seeded-random; it is NOT a proof.
It re-implements each claim from the prose, without importing anything from the repo.
"""
import itertools, math, random
from functools import lru_cache
from collections import defaultdict

RNG = random.Random(20261209)
INF = 10**9
report = {}

# ------------------------------------------------------------------ helpers
def adaptive_depth(nH, ans, T):
    """Exact minimax adaptive query depth to determine T (RSR-P2). ans[q][h]."""
    nQ = len(ans)
    @lru_cache(None)
    def d(S):
        if len({T[h] for h in S}) == 1:
            return 0
        best = INF
        for q in range(nQ):
            cells = defaultdict(list)
            for h in S:
                cells[ans[q][h]].append(h)
            if len(cells) == 1:
                continue
            worst = max(d(frozenset(c)) for c in cells.values())
            best = min(best, 1 + worst)
        return best
    return d(frozenset(range(nH)))

def nonadaptive_min_cover(nH, ans, T):
    nQ = len(ans)
    pairs = [(a, b) for a in range(nH) for b in range(a + 1, nH) if T[a] != T[b]]
    if not pairs:
        return 0
    for r in range(1, nQ + 1):
        for sub in itertools.combinations(range(nQ), r):
            if all(any(ans[q][a] != ans[q][b] for q in sub) for a, b in pairs):
                return r
    return INF

# ------------------------------------------------------------------ 1. RSR-P2
viol = defaultdict(int); gap = 0; tested = 0; finite_cnt = 0
for _ in range(6000):
    nH = RNG.randint(2, 7); nQ = RNG.randint(1, 6)
    alpha = RNG.choice([2, 2, 3])
    ans = [[RNG.randrange(alpha) for _ in range(nH)] for _ in range(nQ)]
    T = [RNG.randrange(RNG.randint(1, 4)) for _ in range(nH)]
    crit = all(any(ans[q][a] != ans[q][b] for q in range(nQ))
               for a in range(nH) for b in range(a + 1, nH) if T[a] != T[b])
    D = adaptive_depth(nH, ans, T)
    tested += 1
    if (D < INF) != crit:
        viol["iff criterion"] += 1
    if D < INF:
        finite_cnt += 1
        if D > min(nQ, nH - 1):
            viol["upper bound min(|Q|,|H|-1)"] += 1
        m = len(set(T))
        if alpha == 2 and D < math.ceil(math.log2(m)):
            viol["log2 lower bound"] += 1
        C = nonadaptive_min_cover(nH, ans, T)
        if D > C:
            viol["adaptive > nonadaptive"] += 1
        if D < C:
            gap += 1
report["P2"] = dict(instances=tested, identifiable=finite_cnt, violations=dict(viol), adaptivity_gap_cases=gap)

# ------------------------------------------------------------------ 2. N3 + controls
n3 = {}
for n in range(1, 7):
    subsets = [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    ans_sub = [[1 if s in S else 0 for s in range(n)] for S in subsets]
    ans_sing = [[1 if s == v else 0 for s in range(n)] for v in range(n)]
    T = list(range(n))
    n3[n] = dict(subset=adaptive_depth(n, ans_sub, T), ceil_log2=math.ceil(math.log2(n)) if n > 1 else 0,
                 singleton=adaptive_depth(n, ans_sing, T), n_minus_1=n - 1)
report["N3_depths"] = n3
assert all(v["subset"] == v["ceil_log2"] and v["singleton"] == v["n_minus_1"] for v in n3.values())

# RSR-1 table and RSR-2 N4/N5 tables
V = "ABCD"
q1 = {"C", "D"}; q2 = {"B", "D"}; c_new = {"A", "D"}
sig = {r: (int(r in q1), int(r in q2), int(r in c_new)) for r in V}
S = ["A", "D"]; Sp = ["B", "C"]
J = lambda X: {sig[r][:2] for r in X}
marg = lambda X, i: {sig[r][i] for r in X}
n5 = dict(J_S=J(S), J_Sp=J(Sp), marg_equal=(marg(S, 0) == marg(Sp, 0) and marg(S, 1) == marg(Sp, 1)),
          parity_S={a ^ b for a, b in J(S)}, parity_Sp={a ^ b for a, b in J(Sp)},
          c_new_equals_xnor=all(sig[r][2] == 1 - (sig[r][0] ^ sig[r][1]) for r in V))
report["N5"] = n5

# ------------------------------------------------------------------ 3. P4 quotient
viol = 0; tested = 0
for _ in range(3000):
    nH = RNG.randint(2, 7); nC = RNG.randint(0, 4)
    F = [[RNG.randrange(2) for _ in range(nH)] for _ in range(nC)]
    sigs = [tuple(F[c][h] for c in range(nC)) for h in range(nH)]
    classes = len(set(sigs))
    M = [RNG.randrange(RNG.randint(1, nH)) for _ in range(nH)]
    fac = all(len({F[c][h] for h in range(nH) if M[h] == z}) <= 1 for c in range(nC) for z in set(M))
    cond2 = all(sigs[a] == sigs[b] for a in range(nH) for b in range(nH) if M[a] == M[b])
    tested += 1
    if fac != cond2: viol += 1
    if fac and len(set(M)) < classes: viol += 1
report["P4"] = dict(tested=tested, violations=viol)

# ------------------------------------------------------------------ 4. RSR-3 P6/P7
def U(K, S, q, o):
    return frozenset(x2 for x in S for (oo, x2) in K[q].get(x, ()) if oo == o)

def admissible(K, S, q):
    return all(K[q].get(x) for x in S)

def W_rank(nx, nq, no, K, T):
    B = [frozenset(c) for r in range(1, nx + 1) for c in itertools.combinations(range(nx), r)]
    rank = {S: 0 for S in B if len({T[x] for x in S}) == 1}
    k = 0
    while True:
        k += 1; new = {}
        for S in B:
            if S in rank: continue
            for q in range(nq):
                if not admissible(K, S, q): continue
                succ = [U(K, S, q, o) for o in range(no)]
                if all((not s) or (s in rank) for s in succ):
                    new[S] = k; break
        if not new: break
        rank.update(new)
    return rank

def belief_by_paths(K, S, transcript):
    cur = set(S)
    for (q, o) in transcript:
        nxt = set()
        for x in cur:
            for (oo, x2) in K[q].get(x, ()):
                if oo == o: nxt.add(x2)
        cur = nxt
    return cur

def trees(k, nq, no):
    if k == 0: return [("stop",)]
    sub = trees(k - 1, nq, no)
    res = [("stop",)]
    for q in range(nq):
        for combo in itertools.product(sub, repeat=no):
            res.append((q, combo))
    return res

def tree_works(K, T, no, tree, S, transcript):
    B = belief_by_paths(K, S, transcript)
    if not B: return True
    if tree[0] == "stop":
        return len({T[x] for x in B}) == 1
    q, kids = tree
    if not all(K[q].get(x) for x in B): return False
    return all(tree_works(K, T, no, kids[o], S, transcript + [(q, o)]) for o in range(no))

viol = 0; tested = 0; nonwin = 0
TREES = {k: trees(k, 2, 2) for k in range(0, 4)}
for _ in range(350):
    nx, nq, no = 4, 2, 2
    K = [dict() for _ in range(nq)]
    for q in range(nq):
        for x in range(nx):
            if RNG.random() < 0.8:
                K[q][x] = {(RNG.randrange(no), RNG.randrange(nx)) for _ in range(RNG.randint(1, 2))}
    T = [RNG.randrange(2) for _ in range(nx)]
    rank = W_rank(nx, nq, no, K, T)
    for S in [frozenset(c) for r in range(1, nx + 1) for c in itertools.combinations(range(nx), r)]:
        for k in range(0, 4):
            exists = any(tree_works(K, T, no, t, S, []) for t in TREES[k])
            in_W = S in rank and rank[S] <= k
            tested += 1
            if exists != in_W: viol += 1
        if S not in rank: nonwin += 1
report["P7"] = dict(tested=tested, violations=viol, beliefs_outside_Wstar=nonwin)

# N6 explicit constructions (augmented (origin,current) states)
def build(states, actions):
    idx = {s: i for i, s in enumerate(states)}
    K = []
    for a in actions:  # a: dict state -> set of (o, state')
        K.append({idx[s]: {(o, idx[s2]) for (o, s2) in tr} for s, tr in a.items()})
    return idx, K

# N6a: erase
st = [("A","A"),("B","B"),("A","C"),("B","C")]
erase = {("A","A"):{(0,("A","C"))}, ("B","B"):{(0,("B","C"))}}
inspect = {("A","C"):{(0,("A","C"))}, ("B","C"):{(0,("B","C"))}}
idx, K = build(st, [erase, inspect])
Tcur = [s[1] for s in st]; Torig = [s[0] for s in st]
rk_cur = W_rank(4, 2, 1, K, Tcur); rk_orig = W_rank(4, 2, 1, K, Torig)
S0 = frozenset([idx[("A","A")], idx[("B","B")]])
n6a = dict(current_target_rank=rk_cur.get(S0), historical_target_rank=rk_orig.get(S0))

# N6b: three origins, q1/q2 collapse to C
st = [("A","A"),("B","B"),("E","E"),("A","C"),("B","C"),("E","C")]
def collapse(bit_for):
    tr = {}
    for o in "ABE":
        tr[(o,o)] = {(1 if o == bit_for else 0, (o,"C"))}
    return tr
stay = {(o,"C"): {(0,(o,"C"))} for o in "ABE"}
idx, K = build(st, [collapse("A"), collapse("B"), stay])
Torig = [s[0] for s in st]
S0 = frozenset(idx[(o,o)] for o in "ABE")
rk = W_rank(6, 3, 2, K, Torig)
n6b = dict(initial_rank=rk.get(S0), static_pairs_separated=True)
# positive control: read-only probe with 3 outputs at initial states
probe = {(o,o): {("ABE".index(o),(o,o))} for o in "ABE"}
idx, K = build(st, [collapse("A"), collapse("B"), stay, probe])
rk = W_rank(6, 4, 3, K, Torig)
n6b["with_readonly_probe_rank"] = rk.get(S0)
report["N6"] = dict(erase=n6a, three_origin=n6b)

# ------------------------------------------------------------------ 5. P9/P10 (Moore machines)
def moore_partitions(N, delta, k):
    E = len(delta)
    ids = {}; part = [ids.setdefault(k[s], len(ids)) for s in range(N)]
    hist = [part[:]]
    while True:
        sig = [(part[s],) + tuple(part[delta[e][s]] for e in range(E)) for s in range(N)]
        ids = {}; new = [ids.setdefault(sg, len(ids)) for sg in sig]
        if len(set(new)) == len(set(part)): break
        part = new; hist.append(part[:])
    return part, hist

def distinguish_len(N, delta, k):
    """Independent: BFS over unordered pairs; min distinguishing-word length or None."""
    E = len(delta); res = {}
    frontier = [(a, b) for a in range(N) for b in range(a + 1, N) if k[a] != k[b]]
    for p in frontier: res[p] = 0
    L = 0
    while frontier:
        L += 1; nxt = []
        for a in range(N):
            for b in range(a + 1, N):
                if (a, b) in res: continue
                for e in range(E):
                    x, y = delta[e][a], delta[e][b]
                    if x == y: continue
                    key = (min(x, y), max(x, y))
                    if key in res and res[key] == L - 1:
                        res[(a, b)] = L; nxt.append((a, b)); break
        frontier = nxt
    return res

# N8 exact
names = "abcdxy"; ix = {c: i for i, c in enumerate(names)}
step = {"a":"c","b":"d","c":"x","d":"y","x":"x","y":"y"}
delta = [[ix[step[c]] for c in names]]
kk = [0,0,0,0,0,1]
part, hist = moore_partitions(6, delta, kk)
def blocks(p):
    d = defaultdict(list)
    for i, b in enumerate(p): d[b].append(names[i])
    return sorted("".join(v) for v in d.values())
n8 = [blocks(h) for h in hist]
dl = distinguish_len(6, delta, kk)
report["N8"] = dict(partitions=n8, a_vs_b_word_len=dl[(ix["a"], ix["b"])])

viol = defaultdict(int); tested = 0; max_ratio = 0
for _ in range(3000):
    N = RNG.randint(2, 9); E = RNG.randint(1, 2); nk = RNG.randint(1, 3)
    delta = [[RNG.randrange(N) for _ in range(N)] for _ in range(E)]
    kk = [RNG.randrange(nk) for _ in range(N)]
    part, hist = moore_partitions(N, delta, kk)
    p0 = len(set(hist[0])); dl = distinguish_len(N, delta, kk)
    tested += 1
    for a in range(N):
        for b in range(a + 1, N):
            eq = part[a] == part[b]
            if eq == ((a, b) in dl): viol["refinement vs pair-marking disagree"] += 1
            if (a, b) in dl and dl[(a, b)] > N - p0: viol["word length > N-p"] += 1
    if len(hist) - 1 > N - p0: viol["strict refinements > N-p"] += 1
    # dynamic sufficiency: random encodings
    for _ in range(6):
        lab = [RNG.randrange(RNG.randint(1, N)) for _ in range(N)]
        i_ok = all(kk[a] == kk[b] for a in range(N) for b in range(N) if lab[a] == lab[b])
        ii_ok = all(lab[delta[e][a]] == lab[delta[e][b]] for e in range(E) for a in range(N)
                    for b in range(N) if lab[a] == lab[b])
        if i_ok and ii_ok:
            if not all(part[a] == part[b] for a in range(N) for b in range(N) if lab[a] == lab[b]):
                viol["sufficient encoding does not refine equiv"] += 1
            if len(set(lab)) < len(set(part)): viol["sufficient encoding smaller than quotient"] += 1
report["P9_P10"] = dict(machines=tested, violations=dict(viol))

# ------------------------------------------------------------------ 6. RSR-5 fixture arithmetic and composition
R = range(4)
subsets4 = [frozenset(i for i in R if m >> i & 1) for m in range(16)]
base = [(s, a, b) for s in R for a in subsets4 for b in subsets4]
perms = list(itertools.permutations(R))
def transport(p, inst):
    s, a, b = inst
    return (p[s], frozenset(p[i] for i in a), frozenset(p[i] for i in b))
presentations = [transport(p, i) for p in perms for i in base]
distinct = set(presentations)
# orbits
seen = set(); orbits = 0
for inst in base:
    if inst in seen: continue
    orbits += 1
    for p in perms: seen.add(transport(p, inst))
# status composition of the 1024 base instances
status = defaultdict(int)
for (s, a, b) in base:
    resp = (int(s in a), int(s in b))
    cons = [r for r in R if (int(r in a), int(r in b)) == resp]
    status["IDENTIFIED" if len(cons) == 1 else "UNDERDETERMINED"] += 1
# "novel" maps relative to acquisition detectors S1={2,3}, S2={1,3}
S1, S2 = frozenset({2,3}), frozenset({1,3})
maps = subsets4
def cls(c):
    f = lambda r: int(r in c)
    if len({f(r) for r in R}) == 1: return "constant"
    if all(f(r) == int(r in S1) for r in R) or all(f(r) == int(r in S2) for r in R): return "equals acquisition detector"
    if all(f(r) == 1 - int(r in S1) for r in R) or all(f(r) == 1 - int(r in S2) for r in R): return "complement of detector"
    if all(f(r) == (int(r in S1) ^ int(r in S2)) for r in R) or all(f(r) == 1 - (int(r in S1) ^ int(r in S2)) for r in R): return "XOR/XNOR of detectors"
    return "other two-bit function"
cl = defaultdict(int)
for c in maps: cl[cls(c)] += 1
func_of_two_bits = all(len({(int(r in c)) for r in R if (int(r in S1), int(r in S2)) == key}) <= 1
                       for c in maps for key in itertools.product([0,1], repeat=2))
report["RSR5_fixtures"] = dict(base_instances=len(base), presentations=len(presentations),
                               distinct_presentations=len(distinct), S4_orbits=orbits,
                               base_status=dict(status), map_classes=dict(cl),
                               every_map_is_function_of_two_probe_bits=func_of_two_bits,
                               novel_maps_per_role=sum(1 for c in maps if cls(c) != "equals acquisition detector"),
                               instances_64=4*16)

# equivariance of the toy semantics (RSR-1 negative control 3)
ok = all(int(s in a) == int(p[s] in {p[i] for i in a}) for p in perms for (s, a, _) in base)
report["N3_label_transport_holds"] = ok

# ------------------------------------------------------------------ print
import pprint
pprint.pprint(report, width=110, sort_dicts=False)
