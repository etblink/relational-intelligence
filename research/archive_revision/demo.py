"""Run one case in a terminal or export all cases as an offline reader."""
import argparse
from itertools import product
import json
from pathlib import Path

from prototype import (NAMES, choose, direct_question, investigate, load,
                       readings, scores, split, statuses)


def example(archive, packet, broad):
    nominal = readings(archive)
    table = investigate(archive, packet, broad)
    values = scores(table, nominal)
    future = choose(values, True)
    policy = {"present": choose(values, False), "future": future,
              "direct": direct_question(packet, future), "none": None}
    return table, values, policy


def describe(proofs):
    def ids(certs):
        return " or ".join(" + ".join(c) for c in sorted(certs)) or "none"
    return f"{NAMES[proofs.status]} (support: {ids(proofs.support)}, opposition: {ids(proofs.opposition)})"


def terminal(archive, cfg, parser):
    pool = readings(archive, cfg.synonyms)
    table, values, policy = example(archive, cfg.packet, readings(archive, True))
    question = policy[cfg.policy]
    branches = split(pool, question)
    if cfg.reply and cfg.reply not in branches:
        parser.error("available replies are " + ", ".join(branches))
    print("Aster", cfg.packet, "·", archive["updates"][cfg.edit]["text"])
    print("Nominal (present, future) scores", values)
    print("One check:", question or "none")
    for answer, group in branches.items():
        if cfg.reply and cfg.reply != answer:
            continue
        print(f"\nReply {answer} · {len(group)} readings")
        for proposal in archive["proposals"]:
            stages = ("old", "now", cfg.edit)
            path = [" or ".join(NAMES[c] for c in statuses(table[s, proposal], group))
                    for s in stages]
            print(f"{proposal:<6} " + " -> ".join(path))
            if cfg.proofs:
                for w in group:
                    print(" ", w.code(), describe(table[cfg.edit, proposal][w]))


def export(archive, path):
    pool = readings(archive, True)
    order = ["old", "now", *archive["updates"]]
    ordinary = set(readings(archive))
    index = {}
    data = dict(archive=archive, stages=order, names=NAMES, cases={},
                worlds=[dict(code=w.code(), ordinary=w in ordinary,
                             **{q: w.reply(q) for q in
                                ("music", "music2", "weaving", "weaving2", "origin")})
                        for w in pool])

    def encode(cell):
        triple = (cell.status, tuple(sorted(cell.support)), tuple(sorted(cell.opposition)))
        return index.setdefault(triple, len(index))

    for packet in map("".join, product(".+-", repeat=4)):
        table, values, policy = example(archive, packet, pool)
        matrix = {p: [[encode(table[s, p][w]) for w in pool] for s in order]
                  for p in archive["proposals"]}
        data["cases"][packet] = dict(matrix=matrix, policy=policy, scores=values)
    data["proofs"] = list(index)
    template = Path(__file__).with_name("reader.html").read_text()
    payload = json.dumps(data, separators=(",", ":")).replace("<", r"\u003c")
    Path(path).write_text(template.replace("/*ARCHIVE_DATA*/null", payload), encoding="utf-8")
    print("Wrote", path)


def main():
    archive = load()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", default="+..-", help="four characters from . + - in M1 M2 W1 W2 order")
    parser.add_argument("--edit", choices=list(archive["updates"]), default="replace_scan")
    parser.add_argument("--policy", choices=["present", "future", "direct", "none"], default="direct")
    parser.add_argument("--synonyms", action="store_true")
    parser.add_argument("--reply", help="omit to see each possible reply separately")
    parser.add_argument("--proofs", action="store_true")
    parser.add_argument("--html", metavar="PATH", help="export the interactive reader instead")
    cfg = parser.parse_args()
    if cfg.html:
        export(archive, cfg.html)
    else:
        if len(cfg.packet) != 4 or set(cfg.packet) - set(".+-"):
            parser.error("supply --packet= followed by four characters from . + -")
        terminal(archive, cfg, parser)


if __name__ == "__main__":
    main()
