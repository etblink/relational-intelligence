"""Conventional baseline with data lineage. Extends trace.py: a check that reads a file made in an earlier study's
folder shares that study with the program it checks, if that program uses code or files from the same folder.
usage: python3 -I lineage.py TREE folder-prefix ..."""
import sys, os, io, json, contextlib
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "trace.py")).read().split("rows = []")[0]
exec(compile(src, "trace.py", "exec"))
import re as _re
def reads(f):
    "data files named in f, including f-strings and paths joined from parts"
    out = set(L[f][1]); t = T[f]; D = [os.path.dirname(f)] + dirs(f, t)
    names = [n.value for n in ast.walk(t) if isinstance(n, ast.Constant) and isinstance(n.value, str) and "\n" not in n.value]
    for v in names:
        if not _re.search(r"\.(json|csv|jsonl|xz|npz|txt)$", v): continue
        for g in D + [os.path.dirname(os.path.dirname(f))] + [os.path.join(os.path.dirname(os.path.dirname(f)), x) for x in names if "/" not in x and x.isidentifier()]:
            c = os.path.normpath(os.path.join(g, v))
            if c in fset: out.add(c)
    return out
rows = []
for f in sorted(py):
    if not f.startswith(pre) or not CHECK.search(os.path.basename(f)[:-3]) or T[f] is None: continue
    d = os.path.dirname(f); studies = [x for x in py if os.path.dirname(x) == d and not CHECK.search(os.path.basename(x)[:-3]) and T[x] is not None]
    if not studies or d.endswith("quantum_information") or "/reviews/" in f: continue
    cl = C[f] | {f}; mine = {x for q in cl for x in reads(q)}
    st = set().union(*[C[x] | {x} for x in studies]) - {f}; theirs = {x for q in st for x in reads(q)}
    up = sorted(x for x in mine if os.path.dirname(x) != d and (os.path.dirname(x) in {os.path.dirname(q) for q in st} or x in theirs))
    direct = sorted(x for x in C[f] if x in st)
    doc = (ast.get_docstring(T[f]) or "").replace("\n", " ")
    rows.append(dict(check=f, shared_code=direct, shared_upstream_data=up, says=doc[:160]))
json.dump(rows, sys.stdout, indent=1)
