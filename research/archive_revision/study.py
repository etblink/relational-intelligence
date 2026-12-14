"""Exhaust the visible packets. Store predictions by reply before scoring them."""
from collections import Counter, defaultdict
import csv
from itertools import product
from pathlib import Path
import sys

from prototype import (QUESTIONS, choose, fixed_rule, investigate, load,
                       readings, scores, snapshot, split, statuses)
from search import bm25, covered, pick

OUT = Path(__file__).with_name("results")


def save(name, rows):
    with (OUT / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def grouped(column, groups):
    return {key: statuses(column, group) for key, group in groups.items()}


def join(d):
    return "|".join(d.values())


def tally(count, prediction, truth):
    if len(prediction) != 1 or prediction == "?":
        count["open"] += 1
    elif prediction == truth:
        count["right"] += 1
    else:
        count["wrong"] += 1


def retrieval(archive, packet, stage, name, column, possible, q, by_reply, totals):
    records = snapshot(archive, packet, stage)
    for bit, sign in enumerate(("+", "-")):
        text = bm25(records, archive["motif"], archive["proposals"][name], bit)
        blind = pick(records, column, possible, bit)
        informed = {k: pick(records, column, group, bit) for k, group in by_reply.items()}
        row = dict(packet=packet, stage=stage, proposal=name, sign=sign, question=q,
                   text=" ".join(text), blind=" ".join(blind),
                   informed="|".join(" ".join(ids) for ids in informed.values()))
        for field in ("exists", "bm25", "no_reply", "reply"):
            flags = []
            for w in possible:
                proofs = column[w][bit]
                if field == "exists":
                    hit = bool(proofs)
                else:
                    ids = {"bm25": text, "no_reply": blind,
                           "reply": informed[w.reply(q)]}[field]
                    hit = covered(ids, proofs)
                flags.append(str(int(hit)))
                totals[sign][field] += int(hit)
            row[field] = "".join(flags)
        yield row


def main():
    OUT.mkdir(exist_ok=True)
    archive = load()
    possible = readings(archive)
    broad = readings(archive, synonyms=True)
    extra = tuple(w for w in broad if w not in possible)
    assert (len(possible), len(extra)) == (8, 24)
    save("readings.csv", [dict(code=w.code(), family="ordinary" if w in possible else "extra",
                               **{q: w.reply(q) for q in QUESTIONS}) for w in possible + extra])
    decisions, questions, searches = [], [], []
    totals = defaultdict(Counter)
    stress = defaultdict(Counter)
    changes, successes, loss, signs = Counter(), Counter(), Counter(), Counter()
    by_sign = defaultdict(Counter)
    gains, reopened = Counter(), Counter()
    stages = ("now", *archive["updates"])
    for digits in product(".+-", repeat=4):
        packet = "".join(digits)
        table = investigate(archive, packet, broad)
        score = scores(table, possible)
        present, future = (choose(score, flag) for flag in (False, True))
        groups = {q: split(possible, q) for q in QUESTIONS}
        wider = split(broad, future)
        costs = score[present][0] - score[future][0]
        gain = score[future][1] - score[present][1]
        assert (costs == gain == 0) or (costs > 0 and gain > 0)
        questions.append(dict(packet=packet, **{q: "/".join(map(str, score[q])) for q in QUESTIONS},
                              present=present, future=future, cost=costs, gain=gain))
        for stage in stages:
            for name in archive["proposals"]:
                col = table[stage, name]
                answers = {q: grouped(col, groups[q]) for q in QUESTIONS}
                fixed = {key: fixed_rule(archive, snapshot(archive, packet, stage),
                                         archive["proposals"][name], future, key)
                         for key in groups[future]}
                old = grouped(table["now", name], groups[future])
                wide = grouped(col, wider)
                none = statuses(col, possible)
                decisions.append(dict(packet=packet, stage=stage, proposal=name,
                                      truth="".join(col[w].status for w in possible), none=none,
                                      **{q: join(answers[q]) for q in QUESTIONS},
                                      fixed=join(fixed), retained=join(old), expanded=join(wide),
                                      extra_truth="".join(col[w].status for w in extra)))
                for w in possible:
                    truth = col[w].status
                    before = table["now", name][w].status
                    key = w.reply(future)
                    predictions = {q: answers[q][w.reply(q)] for q in QUESTIONS}
                    predictions.update(none=none, present=predictions[present],
                                       future=predictions[future], fixed=fixed[key],
                                       retained=old[key], all_checks=truth, expanded=wide[key])
                    for method, prediction in predictions.items():
                        tally(totals[stage, method], prediction, truth)
                        if stage != "now":
                            tally(totals["revised", method], prediction, truth)
                    if stage != "now":
                        after, pre = predictions["future"], predictions["present"]
                        changes[before + truth] += 1
                        if table["old", name][w].status == "O" and truth == "S":
                            reopened[name, stage, after == "S"] += 1
                        if before != truth:
                            tally(totals["changed", "future"], after, truth)
                            tally(totals["changed", "retained"], old[key], truth)
                        if len(after) == 1 and len(pre) > 1:
                            gains[stage] += 1
                        if len(pre) == 1 and len(after) > 1:
                            loss[stage] += 1
                        if len(after) == 1 and fixed[key] == "?":
                            successes[truth] += 1
                        signs[truth] += 1
                if stage == "now":
                    continue
                for w in extra:
                    k = w.reply(future)
                    forced = answers[future][k]
                    tally(stress["restricted"], forced, col[w].status)
                    tally(stress["expanded"], wide[k], col[w].status)
                searches.extend(retrieval(archive, packet, stage, name, col, possible,
                                          future, groups[future], by_sign))
    save("questions.csv", questions)
    save("decisions.csv", decisions)
    save("retrieval.csv", searches)
    methods = ("none", *QUESTIONS, "present", "future", "fixed", "retained",
               "all_checks", "expanded")
    saved = []
    for stage in (*stages, "revised", "changed", "extra"):
        for method in (stress if stage == "extra" else methods):
            count = stress[method] if stage == "extra" else totals[stage, method]
            if not count:
                continue
            saved.append(dict(stage=stage, method=method,
                              **{k: count[k] for k in ("right", "open", "wrong")}))
    save("totals.csv", saved)
    assert sum(row["gain"] for row in questions) == (
        totals["revised", "future"]["right"] - totals["revised", "present"]["right"])
    assert sum(row["cost"] for row in questions) == (
        totals["now", "present"]["right"] - totals["now", "future"]["right"])
    summary = [
        f"Python {sys.version_info.major}.{sys.version_info.minor} / synthetic archive",
        f"{len(questions)} packets, {len(possible)} ordinary readings, {len(extra)} additional",
        f"Packets with a strict exchange: {sum(row['gain'] > 0 for row in questions)}",
        "Packets with tied best present scores: " + str(sum(
            sum(int(row[q].split('/')[0]) == int(row[row['present']].split('/')[0])
                for q in QUESTIONS) > 1 for row in questions)),
        "Correct / unresolved / wrong",
    ]
    for row in saved:
        if row["stage"] in ("now", "revised", "changed", "extra"):
            summary.append("{stage:8} {method:14} {right:5} {open:5} {wrong:5}".format(**row))
    for stage in archive["updates"]:
        summary.append(f"{stage} gained {gains[stage]}, lost {loss[stage]} vs present-first")
    for title, counts in (("Actual revised statuses", signs), ("Now to revised", changes),
                          ("Extra settled over fixed witness", successes)):
        summary.append(title + " " + str(dict(sorted(counts.items()))))
    summary.append("Descriptive follow-up, old opposition to support only")
    for name in archive["proposals"]:
        for stage in archive["updates"]:
            found = reopened[name, stage, True]
            actual = found + reopened[name, stage, False]
            if actual:
                summary.append(f"{name} {stage} recovered {found} of {actual}")
    for sign, counts in by_sign.items():
        summary.append(f"Retrieval {sign} {dict(counts)}")
    result = "\n".join(summary) + "\n"
    (OUT / "summary.txt").write_text(result)
    print(result, end="")


if __name__ == "__main__":
    main()
