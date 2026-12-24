"""Post hoc: rerun faults whose objection was raised inside a shared helper, to record the line that called it. Outcomes are not altered."""
import sys, os, re, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ["stage1.py", "/tmp/trees", "/tmp/stage1", "callers"]
import stage1 as g
from concurrent.futures import ThreadPoolExecutor
R = [json.loads(l) for l in open(g.HERE + "/outcomes.jsonl")]; B = json.load(open(g.HERE + "/baseline.json"))
F = {f["id"]: f for f in json.load(open(g.HERE + "/faults.json"))}
T = [r for r in R if r["outcome"].startswith("check") and re.search(r": raise (ValueError|AssertionError)\((detail|msg|reason|message|why|what)\)$", r["line"])]
def again(r):
    f = F[r["id"]]; tree, steps, _ = g.CASES[f["case"]]; root = g.fresh(tree); p = os.path.join(root, f["file"])
    try:
        import random
        new = g.mutate_code(open(p, encoding="utf8").read(), f["node"])[0] if f["kind"] == "code" else g.mutate_data(p, random.Random(f["seed"]))[0]
        open(p, "w", encoding="utf8", newline="").write(new)
        for st, sec in zip(steps, B[f["case"]]["plain"]):
            x = g.execute(root, st, 20 + 6 * sec)
            if x["code"]:
                d, n = os.path.split(st[2]); a = st[3]
                code = {"s": "import runpy,sys;sys.argv=[sys.argv[1]]+sys.argv[2:];sys.path.insert(0,'.');runpy.run_path(sys.argv[0],run_name='__main__')", "m": "import sys,json;sys.path.insert(0,'.');import importlib;importlib.import_module(sys.argv[1]).run(*json.loads(sys.argv[2]))"}[st[1]]
                q = g.subprocess.run([sys.executable, "-c", code, n] + (list(a) if st[1] == "s" else [json.dumps(a)]), cwd=os.path.join(root, d), env=g.ENV, capture_output=True, text=True)
                e = q.stderr.splitlines(); fr = [(m.group(1), int(m.group(2)), e[i + 1].strip()) for i, l in enumerate(e) if (m := re.match(r'\s*File "([^"]+)", line (\d+)', l)) and m.group(1).startswith(root)]
                if len(fr) > 1: c = fr[-2]; return dict(id=r["id"], same=(x["why"] == r["why"]), caller=f"{os.path.relpath(c[0], root)}:{c[1]}: {c[2]}")
                return dict(id=r["id"], same=(x["why"] == r["why"]), caller=str(fr) + q.stderr[-200:])
    finally: g.shutil.rmtree(os.path.dirname(root), ignore_errors=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(2) as ex: out = list(ex.map(again, T))
    json.dump(out, open(g.HERE + "/callers.json", "w"), indent=0)
    for o in out: print(o["id"], o["same"], o["caller"][:230])
