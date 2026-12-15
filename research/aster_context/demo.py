"""Build the offline examples and check each displayed case against literal fits."""
from pathlib import Path
import json
from audit import replay
from infer import ONE, alternatives, conclusion, history_state, read, refutation, select_cells
from study import observed

ROOT = Path(__file__).resolve().parent


def snapshots():
    cases = {}
    for second in ("1111", "1110", "0000"):
        history = ("0000", second) * 3
        modes = ("guided", "fixed", "full") if second == "1111" else ("full",)
        for mode in modes:
            frames = []
            for error in range(28):
                notes, target = observed(history, "?000", error)
                schedule = select_cells("".join(r[0] for r in notes), mode)
                shown = read(notes, schedule)
                state = history_state(shown)
                masks = alternatives(state, target)
                singles, pairs, answers = replay(shown, target)
                assert singles == (state[1] & ONE).bit_count()
                assert pairs == state[1].bit_count()
                assert answers == {str(i) for i, m in enumerate(masks) if m}
                proof = refutation(shown)
                assert bool(proof) == (singles == 0)
                assert len({(k, n) for k, a, b in proof for n in (a, b)}) == 2*len(proof)
                frames.append(dict(rows=shown + (target,), single=singles, pairs=pairs, proof=proof,
                                   choices=[v.bit_count() for v in masks],
                                   verdict=conclusion(masks)))
            cases[second + mode] = frames
    return cases


if __name__ == "__main__":
    data = json.dumps(snapshots(), separators=(",", ":"))
    template = (ROOT / "reader.html").read_text(encoding="utf-8")
    output = ROOT / "results" / "Aster-context.html"
    output.parent.mkdir(exist_ok=True)
    output.write_text(template.replace("/*CASES*/null", data), encoding="utf-8")
    print("140 example states matched the separate calculation.")
