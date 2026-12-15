"""Step through an inquiry. Export the same finite response trees for offline use."""
import argparse
import json
from pathlib import Path

from meaning import (ALL, ARCHIVE, CELLS, LABELS, PACKETS, QUESTIONS, TARGETS,
                     outcomes, policies, relations, select, split, statuses)

HERE = Path(__file__).resolve().parent
METHODS = ("decision", "relation", "individual", "fixed")
REPLIES = ("", "0", "1", "00", "01", "10", "11")
GLOSS = ("both", "second", "first", "either")
CODES = dict(S="support", O="opposition", C="conflict", G="gap")
MEANING = dict(S="equivalent", D="different", **{"?": "open"})


def inquiry(packet):
    bits = outcomes(packet)
    rules = select(policies(bits))
    result = {}
    for name in METHODS:
        t = rules[name]
        steps = {}
        for reply in REPLIES:
            live = ALL
            q = t[0]
            for j, bit in enumerate(reply):
                live = split(live, q)[int(bit)]
                q = t[1+int(bit)] if j == 0 else None
            states = ["".join(str(i) for i, test in enumerate(options) if test & live)
                      for options in TYPES]
            values = [statuses(c, live) for c in bits]
            steps[reply] = [q, relations(live), states, values]
        result[name] = steps
    return result


def question(q):
    if q == 12:
        return "Do the two surveys use the same source?"
    label, row = LABELS[q].split(".")
    left, right = ("return", "even") if label[0] == "M" else ("even", "mirror")
    state = f"{left} {'passes' if row[0] == '1' else 'fails'} and {right} {'passes' if row[1] == '1' else 'fails'}"
    if label.endswith("diff"):
        names = "cadence and couplet" if label[0] == "M" else "selvedge and pleat"
        return f"If {state}, do {names} give different results?"
    term = next(r["term"] for r in ARCHIVE["imports"] if r["id"] == label)
    return f"If {state}, does {term} pass?"


TYPES = [(ALL ^ (x | y), y & ~x, x & ~y, x & y)
         for x, y in (CELLS[i:i+2] for i in range(0, 8, 2))]


def export(target):
    bundle = dict(records={p: inquiry(p) for p in PACKETS}, codes=CODES,
                  questions=[question(q) for q in QUESTIONS], labels=LABELS, relations=MEANING)
    template = (HERE / "reader.html").read_text(encoding="utf8")
    html = template.replace("/*CASE_DATA*/null", json.dumps(bundle, separators=(",", ":")))
    Path(target).write_text(html, encoding="utf8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", default="..++", help="four signs in M1 M2 W1 W2 order")
    parser.add_argument("--policy", choices=METHODS, default="decision")
    parser.add_argument("--replies", choices=REPLIES, default="", help="up to two replies, 0 no and 1 yes")
    parser.add_argument("--html", help="write the offline reader instead")
    cfg = parser.parse_args()
    if cfg.html:
        export(cfg.html)
        return
    if cfg.packet not in PACKETS:
        parser.error("use --packet= followed by four characters from . + -")
    steps = inquiry(cfg.packet)[cfg.policy]
    for i, bit in enumerate(cfg.replies):
        print(question(steps[cfg.replies[:i]][0]), ("no", "yes")[int(bit)])
    q, fields, tests, values = steps[cfg.replies]
    print("Music", MEANING[fields[0]], "/ weaving", MEANING[fields[1]])
    print("Possible tests in each slot (music: return/even, weaving: even/mirror)")
    for item, state in zip(ARCHIVE["imports"], tests):
        print(item["term"], ", ".join(GLOSS[int(j)] for j in state))
    for (stage, name), s in zip(TARGETS, values):
        print(f"{stage:16} {name:5} " + " or ".join(CODES[k] for k in s))
    if q is not None:
        print("Next check:", question(q))


if __name__ == "__main__":
    main()
