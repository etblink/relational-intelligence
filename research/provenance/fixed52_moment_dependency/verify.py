"""Replay RI-WD-02 with pinned data and the reviewed mathematics consumer."""
import contextlib
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha1, sha256
from io import StringIO
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from moments import canonical, coefficient, evaluator, exhaustive
from withdrawal import test

ARCHIVE = "049469a0b3fe72849708a001906412efdc8ed965958e4f2302804408eecf2608"
CODE = "336d207a07bfec2bc33c2ba476d79b1ebd2ec83d4893da79f35e7be4acc9d6ad"
REPORT = "70e711488bc7ab6f6b390582f6e3b4e6d1a6834c631006777cd287f337bc2ec3"
PINS = {
    "LITERAL_FIXED52_TRIAL_001.json": "1737fd8df46d561530ccc7b8cd3d7f3bc223148d",
    "replay/reconstruction_13fit_2hold.json": "aef623abeed41d60c3c5ce1462c26a4582364964",
    "replay/reconstructed_grouped_integral.json": "9c2fb0559bd8d38b1165adfad469c8791aa43a34",
}
NAMES = ("mass", "H", "aux")


def inputs(archive, donor, root):
    assert sha256(archive.read_bytes()).hexdigest() == ARCHIVE
    with ZipFile(archive) as z:
        assert len(z.infolist()) == 406
        (root / "replay").mkdir()
        for name, pin in PINS.items():
            raw = z.read(name)
            assert sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == pin
            (root / name).write_bytes(raw)
    code = (donor / "audit_mgf_integral.py").read_bytes()
    expected = (donor / "audit_mgf_integral.json").read_bytes()
    if sha256(code).hexdigest() != CODE or sha256(expected).hexdigest() != REPORT:
        raise ValueError("Donor source or receipt mismatch")
    return code.decode(), json.loads(expected)


def execute(source, root, **env):
    env["__file__"] = str(root / "replay" / "audit_mgf_integral.py")
    with contextlib.redirect_stdout(StringIO()):
        exec(compile(source, env["__file__"], "exec"), env)
    return env


def census(table, pivots, series):
    ref = {p: coefficient(p, n) for p, n in table.items() if n}
    assert series == ref
    wrong = sum(n != n / 2**sum(p[3:]) for p, n in ref.items())
    assert wrong > 0
    return dict(indices=len(table), oriented_pivots=pivots, mgf_matches=len(ref),
                parity_zeros=len(table)-len(ref), wrong_offdiag_mismatches=wrong)


def gram_degree(e, p):
    return e[0] + 2*e[1] + 3*e[2] + p


def intervention(code, root, drop=()):
    # Keep the exact consumer after the moment provider. Count only polynomial
    # reads, excluding the two smoke checks. Track signed contributions at +=.
    reads, visited, calls = set(), set(), set()
    parts = defaultdict(F)
    value = evaluator(visited)

    def sanity(p):
        a, b, c, d, e, f = p
        v = value(p)
        if not v:
            return None, F(0)
        return (a+(d+e)//2, b+(d+f)//2, c+(e+f)//2), F(v, 2**sum(p))

    def gram(p):
        return (None, F(0)) if sum(p) in drop else sanity(p)

    def account(output, co, fn, i, j, e, p, kind):
        term = co * fn(i, j, e, p, kind)
        parts[i, j, output, gram_degree(e, p)] += term
        calls.add((i, j, output, e, p, kind))
        return term

    head = code.split("Z=add((1,det(Iminus,6))")[0]
    tail = code[code.index("G=T\n"):code.index("report={'scope'")]
    # Withdraw only at polynomial reads, after the provider sanity checks.
    tail = tail.replace("assert gram_moment(", "assert sanity(")
    tail = tail.replace("ex,m=gram_moment(k)", "reads.add(k);ex,m=gram_moment(k)")
    tail, replacements = re.subn(
        r"B\['(mass|H|aux)'\]\+=co\*moment\(",
        r"B['\1']+=account('\1',co,moment,", tail)
    assert replacements == 4
    state = execute(head + "cap=11\n" + tail, root, gram_moment=gram,
                    account=account, reads=reads, sanity=sanity)
    assert len({(i,j,e,p,k) for i,j,_,e,p,k in calls}) == state["moment"].cache_info().currsize
    assert len({(e,p) for _,_,_,e,p,_ in calls}) == state["covmoment"].cache_info().currsize
    assert state["count"] == 256
    return state["blocks"], reads, visited, calls, parts


def totals(blocks):
    return [sum(b[n] for b in blocks.values()) for n in NAMES]


def margin(vals):
    m, h, a = vals
    return 25*m - 66*(a+h/16)


def run(archive, donor, root):
    code, expected = inputs(archive, donor, root)
    table, pivots = exhaustive(11)
    raw = execute(code, root)
    assert raw["report"] == expected
    report = census(table, pivots, raw["mgf"])
    short = code.replace("cap=11", "cap=10")
    small = execute(short.split("G=T\n")[0], root)["mgf"]
    assert small == {p: v for p, v in raw["mgf"].items() if sum(p) <= 10}
    try:
        execute(short, root)
    except AssertionError as err:
        tb = err.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        assert tb.tb_frame.f_code.co_name == "poly_expect"
        loc = tb.tb_frame.f_locals
        assert gram_degree(loc["e"], loc["p"]) == 11
        report["hard_stop"] = dict(cap=10, terms=len(small), e=loc["e"], p=loc["p"])
    else:
        raise AssertionError("degree guard did not fire")
    full, reads, visited, calls, parts = intervention(code, root)
    assert full == raw["blocks"]
    assert totals(full) == [F(expected["totals"][n]) for n in NAMES]
    assert margin(totals(full)) > 0
    cut, again, _, replay_calls, _ = intervention(code, root, (11,))
    assert again == reads and replay_calls == calls
    for (i, j), block in full.items():
        for n in NAMES:
            assert sum(parts[i,j,n,k] for k in range(12)) == block[n]
            assert block[n] - cut[i,j][n] == parts[i,j,n,11]
    assert len({(i,j,e,p,t) for i,j,_,e,p,t in calls}) == expected["moment_cache"]
    assert len({(e,p) for _,_,_,e,p,_ in calls}) == expected["covmoment_cache"]
    assert {canonical(p) for p in reads if table[p]} == visited
    report.update(section_pairs=raw["count"], blocks_matched=12, totals_matched=3,
                  positive_margin=True, covariance=expected["covmoment_cache"],
                  integrated=expected["moment_cache"])
    report["degree_counts"] = []
    for k in range(12):
        keys = {p for p in reads if sum(p) == k}
        live = {p for p in keys if table[p]}
        report["degree_counts"].append(dict(
            degree=k, generated=sum(sum(p)==k and v!=0 for p,v in table.items()),
            reads=len(keys), nonzero_reads=len(live), orbits=len(set(map(canonical,live))),
            closure=sum(sum(p)==k for p in visited),
            covariance=len({(e,p) for _,_,_,e,p,_ in calls if gram_degree(e,p)==k}),
            integrated=len({(i,j,e,p,t) for i,j,_,e,p,t in calls if gram_degree(e,p)==k})))
    report["unused_indices"] = sorted(set(raw["mgf"]) - reads)
    report["degree_11_requests"] = sorted({(e,p,t,n) for _,_,n,e,p,t in calls
                                           if gram_degree(e,p)==11})
    report["block_contributions_by_degree"] = {
        f"{i},{j}/{n}": [str(parts[i,j,n,k]) for k in range(12)]
        for i,j in sorted(full) for n in NAMES}
    report["withdraw_11"] = dict(
        changed=[f"{i},{j}/{n}" for i,j in sorted(full) for n in NAMES
                 if full[i,j][n]!=cut[i,j][n]],
        full_minus_cut=dict(zip(NAMES,map(str,(a-b for a,b in zip(totals(full),totals(cut)))))),
        full_margin=str(margin(totals(full))), cut_margin=str(margin(totals(cut))))
    report["withdrawals"] = test(report["block_contributions_by_degree"])
    cases = report["withdrawals"]["guarded_pass_masks"]
    report["direct_checks"] = {}
    for mask in cases + [1023, 3071]:
        absent = [k for k in range(12) if not mask>>k & 1]
        observed = intervention(code, root, absent)[0] if absent else full
        for (i,j), block in observed.items():
            for name in NAMES:
                assert block[name] == sum(parts[i,j,name,k] for k in range(12) if mask>>k & 1)
        sums = totals(observed)
        report["direct_checks"][mask] = dict(omitted=absent, totals=list(map(str,sums)),
                                             margin=str(margin(sums)), exact=observed==full)
    return report


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    with TemporaryDirectory() as tmp:
        result = run(Path(sys.argv[1]), Path(sys.argv[2]), Path(tmp))
        print(json.dumps(result, indent=2, sort_keys=True))
