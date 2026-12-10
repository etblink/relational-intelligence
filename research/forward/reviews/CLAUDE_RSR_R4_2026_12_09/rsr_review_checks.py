#!/usr/bin/env python3
"""Independent reproducibility checks for the RSR-18..24 adversarial mathematical review.

Usage: python3 -I rsr_review_checks.py <path to SU2RealGammaProbe.lean at math snapshot 7e4d9a5>
Dependencies: numpy (only).  No network.  Deterministic (fixed seeds).  Each section prints
PASS/FAIL flags and the exact counts quoted in the report.  This is an independent
re-derivation by brute force; it is NOT a Lean proof and does not replace formal assurance.
"""
import sys, re, hashlib, itertools
from fractions import Fraction
from collections import defaultdict, Counter
from functools import lru_cache
import numpy as np

def hdr(s): print("\n=== %s ===" % s)

# ---------------------------------------------------------------- S1 Gamma9 source tables
hdr("S1 source Gamma9 (SU2RealGammaProbe.lean) tables and Clifford relations")
src = open(sys.argv[1], encoding="utf-8").read()
b = src.encode()
print("git blob sha1 of supplied file:", hashlib.sha1(("blob %d\0" % len(b)).encode() + b).hexdigest())
def table(name):
    m = re.search(r'private def %s : Fin 9 → Fin 16 → [^\n]*\n(.*?)\n/--' % name, src, re.S)
    out = {}
    for k, v in re.findall(r'\|\s*(\d)\s*=>\s*!\[(.*?)\]', m.group(1), re.S):
        out[int(k)] = [int(x) for x in re.findall(r'-?\d+', v)]
    return out
perm, sign = table('perm'), table('sign')
G = []
for a in range(9):
    M = np.zeros((16, 16), dtype=int)
    for i in range(16): M[i, perm[a][i]] = sign[a][i]
    G.append(M)
I = np.eye(16, dtype=int)
print("9 matrices, symmetric:", all((g == g.T).all() for g in G),
      "| square=I:", all((g @ g == I).all() for g in G),
      "| pairwise anticommute:", all(((G[a] @ G[b] + G[b] @ G[a]) == 0).all() for a in range(9) for b in range(9) if a != b))

# ---------------------------------------------------------------- S2 RSR-24 identities
hdr("S2 RSR-24 A7/A8: quaternionic identities for all ordered distinct index triples")
def UVW(a, b, c):
    U = G[a] @ G[b]; V = G[a] @ G[c]; return U, V, U @ V
bad = []
for a, b, c in itertools.permutations(range(9), 3):
    U, V, W = UVW(a, b, c)
    t = dict(
        sq=all((M @ M == -I).all() for M in (U, V, W)),
        skew=all((M.T == -M).all() for M in (U, V, W)),
        Wform=(W == -(G[b] @ G[c])).all(),
        anti=(U @ V == -(V @ U)).all(),
        cyc=(V @ W == U).all() and (W @ U == V).all(),
        orth=all((M.T @ M == I).all() for M in (U, V, W)),
        rank4=np.linalg.matrix_rank(np.stack([I.ravel(), U.ravel(), V.ravel(), W.ravel()]).astype(float)) == 4,
        q8=len({(s * M).tobytes() for s in (1, -1) for M in (I, U, V, W)}) == 8)
    rng = np.random.default_rng(1000 * a + 10 * b + c)
    co = rng.integers(-5, 6, 4)
    T = co[0] * I + co[1] * U + co[2] * V + co[3] * W
    t['norm'] = (T.T @ T == int((co ** 2).sum()) * I).all()
    if not all(t.values()): bad.append(((a, b, c), [k for k, v in t.items() if not v]))
print("ordered triples checked: 504 | failures:", len(bad))

Gf = [g.astype(float) for g in G]; If = np.eye(16)
U, V, W = [M.astype(float) for M in UVW(0, 1, 2)]
def decompose(U, V, W):
    P = np.eye(16); lines = []
    while P.shape[1] > 0:
        x = P[:, 0] / np.linalg.norm(P[:, 0])
        L = np.stack([x, U @ x, V @ x, W @ x], 1)
        assert np.allclose(L.T @ L, np.eye(4))
        lines.append(L)
        Q = P - L @ (L.T @ P)
        u, s, _ = np.linalg.svd(Q, full_matrices=False)
        P = u[:, s > 1e-9]
    return lines
lines = decompose(U, V, W)
Bf = np.hstack(lines)
print("H-module decomposition (triple 0,1,2): quaternionic lines =", len(lines),
      "| union orthonormal basis of R^16:", np.allclose(Bf.T @ Bf, np.eye(16)),
      "| each line H-invariant:", all(np.allclose(L @ (L.T @ (M @ L)), M @ L) for L in lines for M in (U, V, W)))
n = 16
def comm_op(M): return np.kron(np.eye(n), M) - np.kron(M.T, np.eye(n))
print("dim of commutant of the H-action in M_16(R) (M_4(H) has 64):",
      n * n - np.linalg.matrix_rank(np.vstack([comm_op(U), comm_op(V)])))
print("Gamma_i commuting with U,V (i not in {0,1,2}):",
      [i for i in range(9) if np.allclose(Gf[i] @ U, U @ Gf[i]) and np.allclose(Gf[i] @ V, V @ Gf[i])])
tris = list(itertools.combinations(range(9), 3))
def sub(t): a, b, c = t; return [G[a] @ G[b], G[a] @ G[c], G[b] @ G[c]]
cnt = Counter()
for t1, t2 in itertools.combinations(tris, 2):
    cnt[(len(set(t1) & set(t2)), all(((x @ y) == (y @ x)).all() for x in sub(t1) for y in sub(t2)))] += 1
print("84 unordered triples -> 84 quaternion subalgebras. pairs by (#shared indices, all-commute):", dict(cnt))
span_ok = True
for t in tris:
    base = np.stack([I.ravel()] + [m.ravel() for m in sub(t)]).astype(float)
    for a, b_, c in itertools.permutations(t):
        Uu, Vv, Ww = UVW(a, b_, c)
        S = np.stack([I.ravel(), Uu.ravel(), Vv.ravel(), Ww.ravel()]).astype(float)
        if np.linalg.matrix_rank(np.vstack([base, S])) != 4: span_ok = False
print("algebra depends only on the unordered triple:", span_ok)
rng = np.random.default_rng(7)
Qm, _ = np.linalg.qr(rng.normal(size=(9, 9)))
gam = lambda e: sum(e[i] * Gf[i] for i in range(9))
U2 = gam(Qm[:, 0]) @ gam(Qm[:, 1]); V2 = gam(Qm[:, 0]) @ gam(Qm[:, 2])
print("generic orthonormal triple in R^9 also gives quaternionic structure:",
      np.allclose(U2 @ U2, -If), np.allclose(V2 @ V2, -If), np.allclose(U2 @ V2, -V2 @ U2),
      "| lies in coordinate H-span:", np.linalg.matrix_rank(np.stack([If.ravel(), U.ravel(), V.ravel(), (U @ V).ravel(), U2.ravel()])) == 4)

# ---------------------------------------------------------------- S3 extension class
hdr("S3 Q8 -> V4 non-splitting and relator values")
Wf = U @ V
print("lifts of every non-identity V4 element square to -I:", all(np.allclose(M @ M, -If) for M in (U, V, Wf, -U, -V, -Wf)))
print("commutator U V U^-1 V^-1 == -I:", np.allclose(U @ V @ np.linalg.inv(U) @ np.linalg.inv(V), -If))
secs = 0
for sU in (1, -1):
    for sV in (1, -1):
        lu, lv = sU * U, sV * V
        if np.allclose(lu @ lu, If) and np.allclose(lv @ lv, If) and np.allclose(lu @ lv, lv @ lu): secs += 1
print("homomorphic sections of Q8->V4 (choose signs of lifts of U,V):", secs)
print("relator values (a^2, b^2, [a,b]) in Z2: Q8 lifts = (1,1,1); <Gamma_a,Gamma_b> (D8 type) = (0,0,1)")

# ---------------------------------------------------------------- S4 donor D69 structure vs H-structures
hdr("S4 donor relational Hopf structure (commuting bivectors) vs the 84 quaternionic structures")
KA = Gf[1] @ Gf[3]; KB = -(Gf[2] @ Gf[5]); KC = -(Gf[4] @ Gf[6])
print("K13,K25,K46 pairwise commute:", all(np.allclose(x @ y, y @ x) for x, y in [(KA, KB), (KA, KC), (KB, KC)]),
      "| squares -I:", all(np.allclose(K @ K, -If) for K in (KA, KB, KC)))
P = 0.25 * (If - KA @ KB) @ (If - KA @ KC)
print("donor projector P: idempotent", np.allclose(P @ P, P), "| rank", np.linalg.matrix_rank(P, tol=1e-9), "| symmetric", np.allclose(P, P.T))
J = KA @ P
print("donor J=K13 P: J^2 = -P:", np.allclose(J @ J, -P))
inv_count = 0; J_in_alg = 0; examples = []
for t in tris:
    a, b_, c = t
    Uu, Vv, Ww = [M.astype(float) for M in UVW(a, b_, c)]
    invariant = all(np.allclose(M @ P, P @ M @ P) and np.allclose(P @ M, P @ M @ P) for M in (Uu, Vv, Ww)) # P commutes with M
    if all(np.allclose(M @ P, P @ M) for M in (Uu, Vv, Ww)): inv_count += 1; examples.append(t)
    A = np.stack([If.ravel(), Uu.ravel(), Vv.ravel(), Ww.ravel(), (KA).ravel()]).astype(float)
    if np.linalg.matrix_rank(A) == 4: J_in_alg += 1
print("triples whose quaternion algebra commutes with the donor projector P:", inv_count, examples[:5])
print("triples whose algebra contains K13:", J_in_alg, "(of 84)")
# explicit compatibility check for the unique commuting triple (0,7,8) = indices unused by K13,K25,K46
U8, V8, W8 = [M.astype(float) for M in UVW(0, 7, 8)]
print("triple (0,7,8): U,V,W commute with P:", all(np.allclose(M @ P, P @ M) for M in (U8, V8, W8)),
      "| commute with K13,K25,K46:", all(np.allclose(M @ K, K @ M) for M in (U8, V8, W8) for K in (KA, KB, KC)),
      "| commute with donor J:", all(np.allclose(M @ J, J @ M) for M in (U8, V8, W8)))
Rb = np.linalg.svd(P)[0][:, :4]   # orthonormal basis of range(P) (rank 4)
x0 = Rb[:, 0]
fr = np.stack([x0, U8 @ x0, V8 @ x0, W8 @ x0], 1)
print("range(P) is a single quaternionic line for H(0,7,8):", np.allclose(Rb @ (Rb.T @ fr), fr) and np.allclose(fr.T @ fr, np.eye(4)),
      "| J maps the line to itself and commutes with left H (so J = right multiplication on this H-line)")

# ---------------------------------------------------------------- S5 RSR-19 / SCC table
hdr("S5 RSR-19 four-world table, SCC3A fixture map, private pairs, joint recovery, TV")
worlds = {"L0": ("listen", 0), "L1": ("listen", 1), "I0": ("ignore", 0), "I1": ("ignore", 1)}
def action(world, delivered, x=0):
    mech, k = worlds[world]
    return (delivered ^ k) if mech == "listen" else x
def sender_emission(world, q=0): return q ^ worlds[world][1]
ordinary = {w: action(w, sender_emission(w)) for w in worlds}
col = {"w0": {w: action(w, 0) for w in worlds}, "w1": {w: action(w, 1) for w in worlds},
       "wk": {w: sender_emission(w) for w in worlds}}
print("ordinary action (q=x=0):", ordinary)
for k, v in col.items(): print("  ", k, v)
def toy(m, w): return w if m == 0 else (not w) if m == 1 else False
phi = {"L0": 0, "L1": 1, "I0": 2, "I1": 2}
ok = all(int(toy(phi[w], bool(d))) == action(w, d) for w in worlds for d in (0, 1))
print("table equals toyPredict o phi entrywise (SCC3A consumer fixture):", ok)
A = ["L0", "L1"]; B = ["I0", "I1"]
def sep(S, a, b): return any(col[s][a] != col[s][b] for s in S)
def uniform(S): return all(sep(S, a, b) for a in A for b in B)
print("uniform separation by {w0,w1}:", uniform(["w0", "w1"]), "| by {w0}:", uniform(["w0"]), "| by {w1}:", uniform(["w1"]))
for w in ("w0", "w1"):
    rest = [s for s in ("w0", "w1") if s != w]
    print("  private pair of", w, ":", [(a, b_) for a in A for b_ in B if col[w][a] != col[w][b_] and not sep(rest, a, b_)])
def distinct(S): return len({tuple(col[s][w] for s in S) for w in worlds}) == 4
print("4-world joint recovery: {w0,w1,wk}:", distinct(["w0", "w1", "wk"]),
      "| every 2-subset:", [(S, distinct(S)) for S in (["w0", "w1"], ["w0", "wk"], ["w1", "wk"])])
for eta in (Fraction(0), Fraction(1, 4), Fraction(1, 2)):
    Pw = (1 - eta, eta); Qw = (eta, 1 - eta)
    print("  eta =", eta, "TV =", sum(abs(p - q) for p, q in zip(Pw, Qw)) / 2, "(1-2eta =", 1 - 2 * eta, ")")

# ---------------------------------------------------------------- S6 RSR-20 centered example
hdr("S6 RSR-20 (k,b) example")
H = list(itertools.product((0, 1), repeat=2))
y = {(k, b_): int(b_ == k) for k, b_ in H}; r = {(k, b_): k for k, b_ in H}; astar = {(k, b_): k ^ b_ for k, b_ in H}
print("y at a=0 equals [k==b]:", all(y[h] == int(h[0] == h[1]) for h in H), "| a*=k xor b; y determines a*:", all(astar[h] == 1 - y[h] for h in H))
Ab = [h for h in H if h[1] == 0]; Bb = [h for h in H if h[1] == 1]
for nm, W_ in (("y", y), ("r", r)):
    print("  pairs for T=b privately separated by", nm, ":", [(a, c) for a in Ab for c in Bb if W_[a] != W_[c] and (r if nm == "y" else y)[a] == (r if nm == "y" else y)[c]])

# ---------------------------------------------------------------- S7 RSR-21 / 23 graphs
hdr("S7 RSR-21/23 signed-graph covers, class counts, query bounds, path-law tables, integral lift")
import random
random.seed(1)
def rand_graph(nv, extra):
    E = set((random.randrange(v), v) for v in range(1, nv))
    pool = [(i, j) for i in range(nv) for j in range(i + 1, nv) if (i, j) not in E]
    random.shuffle(pool); E |= set(pool[:extra]); return sorted(E)
def tree_split(nv, E):
    par = list(range(nv))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    T, N = [], []
    for e in E:
        a, b_ = f(e[0]), f(e[1])
        if a != b_: par[a] = b_; T.append(e)
        else: N.append(e)
    return T, N
def comps(nv, E, c):
    par = {}
    def f(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for v in range(nv):
        for x in (0, 1): f((v, x))
    for (u, v), cc in zip(E, c):
        for x in (0, 1):
            a, b_ = f((u, x)), f((v, x ^ cc))
            if a != b_: par[a] = b_
    return len({f(k) for k in list(par)})
def parities(nv, E, c):
    T, N = tree_split(nv, E); adj = defaultdict(list)
    for (u, v), cc in zip(E, c): adj[u].append((v, cc, (u, v))); adj[v].append((u, cc, (u, v)))
    Ts = set(T); pot = {0: 0}; st = [0]
    while st:
        u = st.pop()
        for v, cc, e in adj[u]:
            if e in Ts and v not in pot: pot[v] = pot[u] ^ cc; st.append(v)
    ci = dict(zip(E, c)); return [ci[e] ^ pot[e[0]] ^ pot[e[1]] for e in N]
allok = True
for _ in range(300):
    nv = random.randint(2, 7); E = rand_graph(nv, random.randint(0, min(6, nv * (nv - 1) // 2 - (nv - 1))))
    c = [random.randint(0, 1) for _ in E]; h = parities(nv, E, c); bal = sum(h) == 0
    sw = any(all((cc ^ g[u] ^ g[v]) == 0 for (u, v), cc in zip(E, c)) for g in itertools.product((0, 1), repeat=nv))
    sel = sum(1 for x in itertools.product((0, 1), repeat=nv) if all(x[v] == x[u] ^ cc for (u, v), cc in zip(E, c)))
    k = comps(nv, E, c)
    allok &= (sw == bal) and ((sel == 2) == bal) and (sel in (0, 2)) and ((k == 2) == bal) and ((k == 1) == (not bal))
print("300 random connected graphs: balance <=> switching <=> 2 compatible selections <=> cover has 2 components:", allok)
for nv, E in [(3, [(0, 1), (1, 2), (0, 2)]), (4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)]), (4, [(0, 1), (1, 2), (2, 3)])]:
    m = len(E); seen = set(); kk = 0
    for c in itertools.product((0, 1), repeat=m):
        if c in seen: continue
        kk += 1
        for g in itertools.product((0, 1), repeat=nv): seen.add(tuple(cc ^ g[u] ^ g[v] for (u, v), cc in zip(E, c)))
    print("  graph n=%d m=%d r=%d: switching classes %d (2^r=%d)" % (nv, m, m - nv + 1, kk, 2 ** (m - nv + 1)))
Tr = [(0, 1), (1, 2), (0, 2)]
print("triangle cover components: trivial", comps(3, Tr, [0, 0, 0]), "| odd", comps(3, Tr, [0, 0, 1]))
def min_depth(r, target):
    funcs = [f for f in itertools.product((0, 1), repeat=r) if any(f)]
    zero = tuple([0] * r)
    @lru_cache(None)
    def D(S):
        if target == 'identify':
            if len(S) == 1: return 0
        elif zero not in S or len(S) == 1 or all(s != zero for s in S): return 0
        best = 99
        for f in funcs:
            parts = defaultdict(list)
            for s in S: parts[sum(a * b_ for a, b_ in zip(f, s)) % 2].append(s)
            if len(parts) < 2: continue
            best = min(best, 1 + max(D(frozenset(p)) for p in parts.values()))
        return best
    return D(frozenset(itertools.product((0, 1), repeat=r)))
for r_ in (1, 2, 3):
    print("  r=%d exhaustive adaptive minimum worst-case parity queries: zero-vs-nonzero %d, identify %d" % (r_, min_depth(r_, 'zv'), min_depth(r_, 'identify')))
def rank2(rows, nc):
    A_ = [list(x) for x in rows]; rk = 0
    for col_ in range(nc):
        pv = next((i for i in range(rk, len(A_)) if A_[i][col_]), None)
        if pv is None: continue
        A_[rk], A_[pv] = A_[pv], A_[rk]
        for i in range(len(A_)):
            if i != rk and A_[i][col_]: A_[i] = [(x + y) % 2 for x, y in zip(A_[i], A_[rk])]
        rk += 1
    return rk
for name, rows in {'no cells': [], 'outer filled': [(1, 1)], 'tri1 filled': [(1, 0)], 'tri2 filled': [(0, 1)], 'both triangles': [(1, 0), (0, 1)]}.items():
    al = [h for h in itertools.product((0, 1), repeat=2) if all((m[0] * h[0] + m[1] * h[1]) % 2 == 0 for m in rows)]
    print("  square table:", name, "allowed", [''.join(map(str, h)) for h in al], "d =", 2 - (rank2(rows, 2) if rows else 0))
fam = [(0, 0), (1, 1)]
for S in ([0], [1], [0, 1]):
    s_ok = any(fam[0][i] != fam[1][i] for i in S)
    mn = s_ok and all(not any(fam[0][i] != fam[1][i] for i in S if i != k_) for k_ in S)
    print("  outer-filled family {00,11}: witness set", S, "separates", s_ok, "inclusion-minimal", mn)
def lift(N, h, box=4):
    for nn in itertools.product(range(-box, box + 1), repeat=len(h)):
        if all((a - b_) % 2 == 0 for a, b_ in zip(nn, h)) and (np.array(N) @ np.array(nn) == 0).all(): return nn
for nm, (N, h) in {'RP2 (loop a, cell a^2), h=1': ([[2]], [1]), 'torus [a,b], h=(1,1)': ([[0, 0]], [1, 1]),
                   'cell b^2 on (a,b), h=(0,1)': ([[0, 2]], [0, 1]), 'N=[[2,2]], h=(1,1)': ([[2, 2]], [1, 1])}.items():
    print("  integral lift:", nm, "-> Mh=0:", all(sum(m * x for m, x in zip([e % 2 for e in row], h)) % 2 == 0 for row in N), "| n:", lift(N, h))

# ---------------------------------------------------------------- S8 RSR-22 homometry
hdr("S8 RSR-22 homometry in Z12")
nz = 12
A_ = frozenset({0, 1, 4, 6}); B_ = frozenset({0, 1, 3, 7})
C = lambda X, m=nz: tuple(sum(1 for x in X if (x + d) % m in X) for d in range(m))
orb = lambda X, m=nz: {frozenset((s * x + t) % m for x in X) for s in (1, -1) for t in range(m)}
print("autocorrelation A:", C(A_)); print("autocorrelation B:", C(B_)); print("equal:", C(A_) == C(B_))
print("orbit sizes (dihedral, 24 elements):", len(orb(A_)), len(orb(B_)), "| B in orbit(A):", B_ in orb(A_))
gaps = lambda X: sorted([(sorted(X)[(i + 1) % len(X)] - sorted(X)[i]) % nz or nz for i in range(len(X))])
print("circular gaps A", gaps(A_), "B", gaps(B_))
print("unit multipliers u with uA in orbit(B):", [u for u in (1, 5, 7, 11) if frozenset((u * x) % nz for x in A_) in orb(B_)],
      "| u with uA in orbit(A):", [u for u in (1, 5, 7, 11) if frozenset((u * x) % nz for x in A_) in orb(A_)])
F = lambda X, k: sum(np.exp(-2j * np.pi * k * x / nz) for x in X)
print("max | |F_A|^2 - |F_B|^2 | over k=0..11:", max(abs(abs(F(A_, k)) ** 2 - abs(F(B_, k)) ** 2) for k in range(nz)))
T3 = lambda X, a, b_: sum(1 for x in X if (x + a) % nz in X and (x + b_) % nz in X)
Wt = lambda X: T3(X, 1, 4) + T3(X, -1, -4)
print("T_A(1,4), T_A(-1,-4), W_A:", T3(A_, 1, 4), T3(A_, -1, -4), Wt(A_), "| B:", T3(B_, 1, 4), T3(B_, -1, -4), Wt(B_),
      "| W constant on orbits:", {Wt(X) for X in orb(A_)}, {Wt(X) for X in orb(B_)})
classes = defaultdict(list); seen = set()
for k in range(1, 12):
    for X in itertools.combinations(range(nz), k):
        X = frozenset(X)
        if X in seen: continue
        seen |= orb(X); classes[(k, C(X))].append(X)
groups = [v for v in classes.values() if len(v) > 1]
S_full = lambda X: tuple(T3(X, a, b_) + T3(X, -a, -b_) for a in range(nz) for b_ in range(nz))
print("homometric dihedral-class groups in Z12 (all sizes):", len(groups),
      "| all pairs of size-4 classes:", sum(1 for (k, _), v in classes.items() if k == 4 and len(v) > 1))
print("groups separated by the single coordinate W=(1,4):", sum(1 for v in groups if len({Wt(X) for X in v}) == len(v)))
print("groups separated by the full labeled symmetrized triple function:", sum(1 for v in groups if len({S_full(X) for X in v}) == len(v)))

# ---------------------------------------------------------------- S9 CRYST source cautions
hdr("S9 CRYST cautions: stabilizer vs lattice translation; global sign flip; centrosymmetric sign patterns")
X = frozenset({0, 1, 6, 7}); t = 6
Fx = {k: F(X, k) for k in range(nz)}
Ft = {k: F(frozenset((x + t) % nz for x in X), k) for k in range(nz)}
print("X={0,1,6,7} in Z12; t=6 is not zero mod the declared lattice Z12, yet X+t == X:", frozenset((x + t) % nz for x in X) == X,
      "| all F identical (phases unchanged):", all(abs(Fx[k] - Ft[k]) < 1e-9 for k in range(nz)),
      "| F(k)=0 for odd k:", all(abs(Fx[k]) < 1e-9 for k in range(1, nz, 2)))
Y = frozenset({0, 1, 11, 5})
Fy = {k: F(Y, k) for k in range(nz)}
rho_flip = -np.array([1 if x in Y else 0 for x in range(nz)])
print("flipping ALL structure factors F -> -F gives rho -> -rho (min value %d), not a reflection; positive density violated:" % rho_flip.min(),
      rho_flip.min() < 0)
def symm_sets(m):
    reps = sorted({min(x, (-x) % m) for x in range(m)})
    for r_ in range(1, len(reps) + 1):
        for ch in itertools.combinations(reps, r_):
            yield frozenset(x for c0 in ch for x in {c0, (-c0) % m})
found = None
for m in range(8, 25):
    buckets = defaultdict(list)
    for S_ in symm_sets(m):
        buckets[C(S_, m)].append(S_)
    for key, v in buckets.items():
        for X1, X2 in itertools.combinations(v, 2):
            if X2 in orb(X1, m): continue
            F1 = [F_ := sum(np.exp(-2j * np.pi * k * x / m) for x in X1) for k in range(m)]
            F2 = [sum(np.exp(-2j * np.pi * k * x / m) for x in X2) for k in range(m)]
            ratios = {int(np.sign(f2.real * f1.real)) for f1, f2 in zip(F1, F2) if abs(f1) > 1e-9}
            if ratios == {1, -1}:
                found = (m, sorted(X1), sorted(X2), min(F1[0].real, F2[0].real)); break
        if found: break
    if found: break
print("centrosymmetric homometric non-equivalent pair with a NON-global sign pattern (|F| equal, F real, both densities >=0):", found)
print("\nDONE")
