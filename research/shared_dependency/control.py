"""Positive control: the known RI-WD-06 fault must come out silent. Same steps and rules as stage 1; not scored."""
import sys, json; sys.argv = ["stage1.py", "/tmp/trees", "/tmp/stage1", "control"]
import stage1 as g
from cases import s, P, M
D = P + "/assumption_diagnosis"; steps = [s("B", D, "audit.py", "results.json"), s("S", D, "distance.py", "distance.json")]
g.CASES["control"] = (M, steps, [D + "/audit.py"]); base = g.baseline("control"); print("unmodified reproduces:", base["ok"])
src = open(f"{g.TREES}/{M}/research/{D}/audit.py").read()
def run(a, b):
    assert src.count(a) == 1, a
    root = g.fresh(M); open(root + "/" + D + "/audit.py", "w").write(src.replace(a, b)); codes = [g.execute(root, st, 300) for st in steps]
    now = g.results(root, steps, base["check_only"]); print("  exit codes", [c["code"] for c in codes], "changed:", [k for k in now if now[k] != base["results"][k]], codes[-1]["why"])
if __name__ == "__main__":
    print("known fault, expected silent:"); run("cubic=z[1]*z[4]*(z[1]-1)", "cubic=z[1]*z[4]*(z[1]+1)")
    print("harmless reordering, expected no change:"); run("cubic=z[1]*z[4]*(z[1]-1)", "cubic=(z[1]-1)*z[4]*z[1]")
    print("larger fault, expected objection:"); run("cubic=z[1]*z[4]*(z[1]-1)", "cubic=z[1]*z[4]")
