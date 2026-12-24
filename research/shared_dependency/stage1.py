"""Stage 1: does sharing hide a fault? Injects one small fault at a time into a component that both a study and
its check use, in a disposable copy, reruns both, and records whether any check notices. No model is used.
usage: stage1.py TREES WORK baseline | plan | run | elsewhere [workers]
(writes baseline.json, faults.json, outcomes.jsonl, elsewhere.jsonl here)"""
import ast, collections, concurrent.futures as cf, copy, csv, hashlib, io, json, os, random, re, shutil, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cases import CASES
TREES, WORK, MODE = sys.argv[1:4]; SEED, PER_CASE = 20261223, 20
ENV = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}; ENV.update(PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
TRACE = r'''
import sys, os, json, runpy, importlib
out, kind, target, args = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]; root = os.path.realpath(os.environ["RI_ROOT"]); lines, files, wrote = set(), set(), set()
mon = sys.monitoring; mon.use_tool_id(3, "ri")
def hit(code, line):
    if code.co_filename.startswith(root): lines.add((os.path.relpath(code.co_filename, root), line))
    return mon.DISABLE
mon.register_callback(3, mon.events.LINE, hit); mon.set_events(3, mon.events.LINE)
def aud(e, a):
    if e == "open" and isinstance(a[0], (str, bytes, os.PathLike)):
        p = os.path.realpath(os.fsdecode(a[0]))
        if p.startswith(root): (files if a[1] is None or "r" in str(a[1]) else wrote).add(os.path.relpath(p, root))
sys.addaudithook(aud)
try:
    sys.path.insert(0, os.getcwd())
    if kind == "s": sys.argv = [target] + args; runpy.run_path(os.path.join(os.getcwd(), target), run_name="__main__")
    elif kind == "m": importlib.import_module(target).run(*json.loads(args[0]))
    else: getattr(importlib.import_module(target), json.loads(args[0])[0])()
finally:
    mon.set_events(3, 0); json.dump([sorted(lines), sorted(files), sorted(wrote)], open(out, "w"))
'''
def execute(root, step, limit, trace=None):
    role, kind, target, args, out, err = step; d, name = os.path.split(target); cwd = os.path.join(root, d); env = dict(ENV)
    if trace:
        env["RI_ROOT"] = root; tail = list(args) if kind == "s" else [json.dumps(args)]
        cmd = [sys.executable, "-c", TRACE, trace, kind, name] + tail
    elif kind == "s": cmd = [sys.executable, name] + list(args)
    elif kind == "m": cmd = [sys.executable, "-c", "import sys,json;sys.path.insert(0,'.');import importlib;importlib.import_module(sys.argv[1]).run(*json.loads(sys.argv[2]))", name, json.dumps(args)]
    else: cmd = [sys.executable, "-c", "import sys,importlib;sys.path.insert(0,'.');getattr(importlib.import_module(sys.argv[1]),sys.argv[2])()", name, args[0]]
    t = time.time()
    try: r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, timeout=limit)
    except subprocess.TimeoutExpired: return dict(code="timeout", sec=limit, why="", line="")
    if r.returncode == 0:
        for f, b in ((out, r.stdout), (err, r.stderr)):
            if f: open(os.path.join(cwd, f), "wb").write(b)
    e = r.stderr.decode("utf8", "replace").strip().splitlines(); why = e[-1][:200] if r.returncode and e else ""
    src = [(m.group(1), int(m.group(2)), e[i + 1].strip()[:200] if i + 1 < len(e) else "") for i, l in enumerate(e) if (m := re.match(r'\s*File "([^"]+)", line (\d+)', l))] if r.returncode else []
    src = [x for x in src if x[0].startswith(root)] or src
    return dict(code=r.returncode, sec=round(time.time() - t, 2), why=why, line=(os.path.relpath(src[-1][0], root) + ": " + src[-1][2]) if src else "")
def fresh(tree):
    os.makedirs(WORK, exist_ok=True); d = os.path.realpath(tempfile.mkdtemp(dir=WORK)); shutil.copytree(f"{TREES}/{tree}/research", d + "/research", ignore=shutil.ignore_patterns("*.zip", "reviews", "agape", "formal", "freeze", "forward")); return d + "/research"
def digest(root, folder):
    o = {}
    for dp, _, fs in os.walk(os.path.join(root, folder)):
        for f in fs:
            if not f.endswith((".py", ".md", ".html")): p = os.path.join(dp, f); o[os.path.relpath(p, root)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return o
def folders(steps, role): return sorted({os.path.dirname(x[2]) for x in steps if x[0] == role})
def results(root, steps, check_only=()):
    "files written by study steps (what only the check writes is not a study result)"
    o = {}
    for f in {*folders(steps, "S"), *folders(steps, "B")}: o.update(digest(root, f))
    own = {os.path.join(os.path.dirname(x[2]), y) for x in steps if x[0] == "C" for y in x[4:6] if y}
    return {k: v for k, v in o.items() if k not in own and k not in check_only}
def baseline(name):
    tree, steps, comps = CASES[name]; root = fresh(tree); before = results(root, steps); rec = []; cov = {r: [set(), set(), set()] for r in "SCUB"}
    try:
        for i, st in enumerate(steps):
            t = os.path.join(root, f"_t{i}.json"); r = execute(root, st, 900, t); rec.append(r)
            if r["code"]: break
            a, b, w = json.load(open(t)); cov[st[0]][0] |= set(map(tuple, a)); cov[st[0]][1] |= set(b); cov[st[0]][2] |= set(w); os.remove(t)
        ok = all(r["code"] == 0 for r in rec); only = sorted(cov["C"][2] - cov["S"][2] - cov["U"][2]); after = results(root, steps, only) if ok else {}
        reads = cov["C"][1]; made = [x for x in steps if x[0] == "U" and any(os.path.join(os.path.dirname(x[2]), y) in reads for y in x[4:6] if y)]
        both = cov["B"][0]; check = cov["C"][0] | (cov["U"][0] if made else set())            # producers of data the check reads count as its side
        shared = {c: sorted({l for f, l in (cov["S"][0] & check) | both if f == c}) for c in comps if c.endswith(".py")}
        data = [c for c in comps if not c.endswith(".py") and (c in cov["S"][1] and c in cov["C"][1] or c in cov["B"][1])]
        clean = fresh(tree); plain = [execute(clean, st, 900) for st in steps] if ok else []; again = results(clean, steps, only) if ok else {}; shutil.rmtree(os.path.dirname(clean))
        return dict(case=name, ok=ok and again == after and all(r["code"] == 0 for r in plain), same_as_archive=sorted(k for k in after if before.get(k) != after[k]), steps=rec, plain=[r["sec"] for r in plain], shared_lines=shared, shared_data=data, check_only=only, results=after)
    finally: shutil.rmtree(os.path.dirname(root))
CMP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.In: ast.NotIn, ast.NotIn: ast.In}
BIN = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Add, ast.BitAnd: ast.BitOr, ast.BitOr: ast.BitAnd, ast.BitXor: ast.BitOr, ast.LShift: ast.RShift, ast.RShift: ast.LShift}
def sites(tree, lines):
    "small changes on lines that both sides executed; assertions and messages are left alone"
    skip = {id(x) for n in ast.walk(tree) if isinstance(n, (ast.Assert, ast.Raise, ast.JoinedStr)) for x in ast.walk(n)}; out = []
    for i, n in enumerate(ast.walk(tree)):
        if id(n) in skip or getattr(n, "lineno", None) not in lines: continue
        if isinstance(n, ast.Constant) and type(n.value) is int and abs(n.value) < 10**6: out.append((i, "number plus one"))
        elif isinstance(n, ast.Compare) and len(n.ops) == 1 and type(n.ops[0]) in CMP: out.append((i, "comparison changed"))
        elif isinstance(n, ast.BinOp) and type(n.op) in BIN: out.append((i, "operator changed"))
        elif isinstance(n, ast.BoolOp): out.append((i, "and/or swapped"))
        elif isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not): out.append((i, "not removed"))
    return out
def mutate_code(src, i):
    t = ast.parse(src); n = list(ast.walk(t))[i]; was = ast.unparse(n)
    if isinstance(n, ast.Constant): n.value += 1
    elif isinstance(n, ast.Compare): n.ops[0] = CMP[type(n.ops[0])]()
    elif isinstance(n, ast.BinOp): n.op = BIN[type(n.op)]()
    elif isinstance(n, ast.BoolOp): n.op = ast.Or() if isinstance(n.op, ast.And) else ast.And()
    else: n.operand = ast.UnaryOp(ast.Not(), n.operand)       # not not x
    new = ast.unparse(n)
    return ast.unparse(t) + "\n", was, new, n.lineno
def leaves(x, p=()):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + (k,))
    elif isinstance(x, list):
        if len(x) > 1: yield p, "list"
        for k, v in enumerate(x): yield from leaves(v, p + (k,))
    else: yield p, "leaf"
def mutate_data(path, rng):
    raw = open(path, encoding="utf8", newline="").read()
    if path.endswith(".csv"):
        rows = list(csv.reader(io.StringIO(raw))); k = rng.randrange(1, len(rows)); op = rng.choice(["row dropped", "row duplicated", "value changed", "value changed"]); note = f"row {k}"
        if op == "row dropped": del rows[k]
        elif op == "row duplicated": rows.insert(k, list(rows[k]))
        else:
            cols = [c for c in range(len(rows[0])) if len({r[c] for r in rows[1:]}) > 1]; c = rng.choice(cols); v = rng.choice(sorted({r[c] for r in rows[1:]} - {rows[k][c]})); note += f", {rows[0][c]}: {rows[k][c]} -> {v}"; rows[k][c] = v
        b = io.StringIO(); csv.writer(b, lineterminator="\r\n" if "\r\n" in raw else "\n").writerows(rows); return b.getvalue(), op, note
    x = json.loads(raw); L = list(leaves(x)); p, kind = rng.choice(L); par = x
    for q in p[:-1]: par = par[q]
    if kind == "list":
        l = par[p[-1]] if p else x; k = rng.randrange(len(l)); op = rng.choice(["entry dropped", "entry duplicated"]); note = f"{'/'.join(map(str, p))}[{k}]"; (l.pop(k) if op == "entry dropped" else l.insert(k, copy.deepcopy(l[k])))
    else:
        v = par[p[-1]]; op = "value changed"; j = None
        if isinstance(v, bool): w = not v
        elif isinstance(v, (int, float)): w = v + 1
        elif isinstance(v, str) and len(v) > 20 and " " not in v: j = rng.randrange(len(v)); w = v[:j] + rng.choice(sorted(set(v) - {v[j]}) or ["?"]) + v[j + 1:]
        else:
            pool = sorted({y for q, t in L if t == "leaf" and q and q[-1] == p[-1] for y in [__import__("functools").reduce(lambda a, b: a[b], q, x)] if isinstance(y, str) and y != v}); w = rng.choice(pool) if pool else str(v) + "x"
        par[p[-1]] = w; note = f"{'/'.join(map(str, p))}: {str(v)[:40]} -> {str(w)[:40]}" if j is None else f"{'/'.join(map(str, p))}: character {j}"
    return json.dumps(x), op, note
def make(name, base):
    tree, steps, comps = CASES[name]; rng = random.Random(f"{SEED}:{name}"); pool = []; top = f"{TREES}/{tree}/research/"
    for c, L in base["shared_lines"].items():
        if L: pool += [("code", c, i, op) for i, op in sites(ast.parse(open(top + c, encoding="utf8").read()), set(L))]
    data = base["shared_data"]; want = PER_CASE if not data else (PER_CASE if not pool else PER_CASE // 2); out, seen = [], set()
    if pool: out += [dict(kind="code", file=c, node=i, op=op) for _, c, i, op in rng.sample(pool, min(len(pool), PER_CASE - (want if data else 0)))]
    tries = 0
    while data and len([f for f in out if f["kind"] == "data"]) < want and tries < 500:
        tries += 1; c = rng.choice(data); s = rng.randrange(10**9); new, op, note = mutate_data(top + c, random.Random(s))
        if (c, note, op) in seen: continue
        seen.add((c, note, op)); out.append(dict(kind="data", file=c, seed=s, op=op, note=note))
    for k, f in enumerate(out):
        f.update(case=name, id=f"{name}#{k:02d}")
        if f["kind"] == "code": _, was, new, ln = mutate_code(open(top + f["file"], encoding="utf8").read(), f["node"]); f["note"] = f"line {ln}: {was[:90]} -> {new[:90]}"
    return out, len(pool)
def difference(old, new):
    "a short account of how one result file changed, kept so that a silent outcome can be read by hand"
    if not os.path.exists(old) or not os.path.exists(new): return "file appeared or disappeared"
    a, b = (open(p, encoding="utf8", errors="replace").read() for p in (old, new))
    try:
        if old.endswith(".json"):
            def flat(x): return {"/".join(map(str, p)): y for p, k in leaves(x) if k == "leaf" for y in [__import__("functools").reduce(lambda u, v: u[v], p, x)]}
            x, y = flat(json.loads(a)), flat(json.loads(b)); d = [k for k in [*x, *(k for k in y if k not in x)] if x.get(k) != y.get(k)]
            return f"{len(d)} of {len(x)} values: " + "; ".join(f"{k}: {str(x.get(k))[:40]} -> {str(y.get(k))[:40]}" for k in d[:12])
    except ValueError: pass
    x, y = a.splitlines(), b.splitlines(); d = [i for i in range(max(len(x), len(y))) if x[i:i + 1] != y[i:i + 1]]
    return f"{len(d)} of {len(x)} lines: " + "; ".join(f"{i + 1}: {''.join(x[i:i + 1])[:90]} -> {''.join(y[i:i + 1])[:90]}" for i in d[:6])
def trial(f, base):
    tree, steps, comps = CASES[f["case"]]; root = fresh(tree); p = os.path.join(root, f["file"])
    try:
        new = mutate_code(open(p, encoding="utf8").read(), f["node"])[0] if f["kind"] == "code" else mutate_data(p, random.Random(f["seed"]))[0]
        open(p, "w", encoding="utf8", newline="").write(new); how = None; checked = None
        for st, sec in zip(steps, base["plain"]):
            r = execute(root, st, 20 + 6 * sec)
            if r["code"]:
                a = "AssertionError" in r["why"] or "SystemExit" in r["why"] or (r["code"] == 1 and not re.search(r"\b\w+(Error|Exception|Iteration)\b", r["why"]))
                how = ("check" if st[0] in "CB" else "study") + (" timed out" if r["code"] == "timeout" else " objected" if a else " crashed"); break
        if how is None or how.startswith("check"):
            now = results(root, steps, base["check_only"]); ch = sorted(k for k in set(now) | set(base["results"]) if now.get(k) != base["results"].get(k))
        else: ch = None
        if how is None: how = "silent" if ch else "no effect"
        return dict(f, outcome=how, why=r["why"], line=r["line"], step=st[2], changed=ch and ch[:8], n_changed=ch and len(ch), detail={k: difference(f"{TREES}/{tree}/research/{k}", os.path.join(root, k)) for k in (ch or [])[:8]} if how == "silent" else None)
    except Exception as e: return dict(f, outcome="harness error", why=repr(e)[:200])
    finally: shutil.rmtree(os.path.dirname(root), ignore_errors=True)
if __name__ == "__main__":
    W = int(sys.argv[4]) if len(sys.argv) > 4 else 2; bp, fp, op = (os.path.join(HERE, x) for x in ("baseline.json", "faults.json", "outcomes.jsonl"))
    if MODE == "baseline":
        B = json.load(open(bp)) if os.path.exists(bp) else {}
        with cf.ThreadPoolExecutor(W) as ex:
            for b in ex.map(baseline, [c for c in CASES if not B.get(c, {}).get("ok")]):
                B[b["case"]] = b; json.dump(B, open(bp, "w"), indent=0); print(b["case"], "OK" if b["ok"] else "NOT REPRODUCED", "sec", sum(b["plain"]) if b["plain"] else "", "differs from archive:", b["same_as_archive"][:3], "shared lines", {k.split("/")[-1]: len(v) for k, v in b["shared_lines"].items()}, "data", b["shared_data"], [r["why"] + " @ " + r["line"] for r in b["steps"] if r["code"]], flush=True)
    if MODE == "plan":
        B = json.load(open(bp)); out = []
        for c in CASES:
            if B[c]["ok"]: a, n = make(c, B[c]); out += a; print(c, len(a), "faults from", n, "code sites and", len(B[c]["shared_data"]), "data files")
        json.dump(out, open(fp, "w"), indent=0); print(len(out), "faults")
    if MODE == "run":
        B = json.load(open(bp)); done = {json.loads(l)["id"] for l in open(op)} if os.path.exists(op) else set(); todo = [f for f in json.load(open(fp)) if f["id"] not in done]
        with cf.ThreadPoolExecutor(W) as ex, open(op, "a") as o:
            for r in cf.as_completed([ex.submit(trial, f, B[f["case"]]) for f in todo]): o.write(json.dumps(r.result()) + "\n"); o.flush()
        print("finished", len(todo))
    if MODE == "elsewhere":        # each silent fault again, against every other case in the same tree that shares the component
        B = json.load(open(bp)); ep = os.path.join(HERE, "elsewhere.jsonl"); done = {(r["id"], r["case"]) for r in map(json.loads, open(ep))} if os.path.exists(ep) else set()
        S = [r for r in map(json.loads, open(op)) if r["outcome"] == "silent"]; F = {f["id"]: f for f in json.load(open(fp))}
        todo = [dict(F[r["id"]], case=c) for r in S for c in CASES if c != r["case"] and CASES[c][0] == CASES[r["case"]][0] and (B[c]["shared_lines"].get(r["file"]) or r["file"] in B[c]["shared_data"]) and (r["id"], c) not in done]
        with cf.ThreadPoolExecutor(W) as ex, open(ep, "a") as o:
            for r in cf.as_completed([ex.submit(trial, f, B[f["case"]]) for f in todo]): o.write(json.dumps(r.result()) + "\n"); o.flush()
        print("finished", len(todo))
