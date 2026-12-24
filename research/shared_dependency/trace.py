"""Conventional static tracer: what does a 'separate check' share with the study it checks?
Follows imports, dynamic loads and named input files between repository files, and finds copied functions.
Reads source only; runs nothing from the repository.
usage: python3 -I trace.py TREE [folder-prefix ...]"""
import ast, json, os, re, sys, collections
root = os.path.abspath(sys.argv[1]); pre = tuple(sys.argv[2:]) or ("research/",)
files = [os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs]
fset = set(files); py = [f for f in files if f.endswith(".py")]; byname = collections.defaultdict(list)
for f in py: byname[os.path.basename(f)[:-3]].append(f)
CHECK = re.compile(r"(^|_)(check|verify|reference|audit|crosscheck|guard|controls?|score|test)(_|$)|^test_|reference_check")
def parse(f):
    try: return ast.parse(open(os.path.join(root, f), encoding="utf-8").read())
    except Exception as e: return None
T = {f: parse(f) for f in py}
def dirs(f, t):
    "folders this file can import from: its own, plus any folder built from string parts in the file"
    d = [os.path.dirname(f)]; parts = {n.value for n in ast.walk(t) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    for g in {os.path.dirname(x) for x in py}:
        if os.path.basename(g) in {p.strip("./").split("/")[-1] for p in parts if p}: d.append(g)
    return d
def links(f):
    t = T[f]; code, data = set(), set()
    if t is None: return code, data
    D = dirs(f, t); mods = set()
    for n in ast.walk(t):
        if isinstance(n, ast.Import): mods |= {a.name.split(".")[-1] for a in n.names}
        if isinstance(n, ast.ImportFrom) and n.module: mods.add(n.module.split(".")[-1])
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and re.search(r"\.(py|json|csv|txt|jsonl|xz|npz)$", n.value) and "\n" not in n.value:
            v = n.value; hit = [c for c in dict.fromkeys(os.path.normpath(os.path.join(g, v)) for g in D + [""]) if c in fset and c != f]
            if not hit and "/" not in v:
                hit = [x for x in files if os.path.basename(x) == v and os.path.dirname(x) in D]
            named = [h for h in hit if os.path.dirname(h) != os.path.dirname(f)]   # another folder is named in this file: keep all of those
            for h in (named or hit[:1]) + ([] if v.endswith(".py") else hit[:1]): (code if h.endswith(".py") else data).add(h)
    for m in mods:
        c = [x for x in byname.get(m, []) if os.path.dirname(x) in D and x != f]
        if c: code.add(sorted(c, key=lambda x: D.index(os.path.dirname(x)))[0])
    return code - {f}, data
L = {f: links(f) for f in py}
def closure(f):
    seen, st = set(), [f]
    while st:
        for c in L[st.pop()][0]:
            if c not in seen: seen.add(c); st.append(c)
    return seen - {f}
C = {f: closure(f) for f in py}
def funcs(f):
    out = {}
    if T[f] is None: return out
    class N(ast.NodeTransformer):
        def __init__(s): s.m = {}
        def nm(s, x): return s.m.setdefault(x, "v%d" % len(s.m))
        def visit_Name(s, n): n.id = s.nm(n.id); return n
        def visit_arg(s, n): n.arg = s.nm(n.arg); n.annotation = None; return n
    for n in ast.walk(ast.parse(ast.unparse(T[f]))):
        if isinstance(n, ast.FunctionDef):
            k = n.name; size = sum(1 for _ in ast.walk(n)); n.name = "f"; n.returns = None; n.decorator_list = []
            if n.body and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", 0), ast.Constant): n.body = n.body[1:] or [ast.Pass()]
            if size >= 40: out[ast.dump(N().visit(n))] = (k, size)
    return out
Fn = {f: funcs(f) for f in py}
rows = []
for f in sorted(py):
    if not f.startswith(pre) or not CHECK.search(os.path.basename(f)[:-3]): continue
    d = os.path.dirname(f)
    for p in sorted(x for x in py if os.path.dirname(x) == d and x != f and not CHECK.search(os.path.basename(x)[:-3])):
        calls = p in C[f]; common = (C[f] & C[p]) ; clone = [(a[0], Fn[p][h][0], a[1]) for h, a in Fn[f].items() if h in Fn[p]]
        data = L[f][1] & L[p][1]
        rows.append(dict(check=f, study=p, check_imports_study=calls, shared_modules=sorted(common), copied_functions=clone, shared_inputs=sorted(data)))
json.dump(rows, sys.stdout, indent=1)
