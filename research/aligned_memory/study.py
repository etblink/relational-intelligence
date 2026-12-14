"""Run the matched-memory comparison with an explicit readback budget."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

from fit import alignment, fit
from panels import PAIRS, facts, groups, label_view, match_view, panels, positive_pairs, require
from questions import (ambiguous_after_archive, arrivals, choose, compact_archive,
                       compact_withdrawal, filter_reply, observe, possible, truth, withdrawals)

ARCHIVED_PAIRS = Path(__file__).resolve().parent.parent / "future_memory" / "merges.csv"
SCORE_FIELDS = ("cases", "definite_before", "repaired", "open_after", "open_after_all")


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)


def make(world):
    left = label_view(world)
    right = match_view(world)
    graphs = positive_pairs(world)
    encodings = {"list_first": fit(left, graphs["first"]),
                 "table_first": fit(right, graphs["first"]),
                 "table_second": fit(right, graphs["second"]),
                 "list_both": fit(left, graphs["both"]),
                 "table_both": fit(right, graphs["both"])}
    with ARCHIVED_PAIRS.open(newline="", encoding="utf-8") as f:
        encodings["archived"] = compact_archive(world, csv.DictReader(f))
    encodings["withdrawal"] = compact_withdrawal(world)
    spaces = [("list_first", "table_first"), ("list_first", "table_second"),
              ("list_first", "table_both"), ("list_both", "table_both")]
    heads = {"list": left, "table": right}
    return encodings, spaces, heads


def check_old(bits, encodings):
    old = [withdrawals(word) for word in bits]
    for name, codes in encodings.items():
        counts = Counter(codes)
        require(len(counts) <= 2048, (name, "budget"))
        require(len(set(zip(codes, old))) == len(counts), (name, "withdrawal"))
        if name != "withdrawal":
            require(Counter(counts.values()) == {1: 1392, 2: 656}, (name, counts))
        print(name, len(counts), "states across", len(old)*len(old[0]), "withdrawal decisions")


def display(mask):
    if mask is None:
        return ""
    axis, pair = divmod(mask.bit_length() - 1, len(PAIRS))
    a, b = PAIRS[pair]
    return f"AS"[axis] + str(a+1) + str(b+1)


def save_witness(witnesses, strategy, archive_name, query, fact, ids, world, words, needed):
    # Save a pair of rival panels before any reply is seen.
    if fact is None:
        mask = sum(query.archive(archive_name))
        reply_key = lambda word: word & mask
    else:
        reply_key = lambda word: 0
    earlier = {}
    for panel_id, word in zip(ids, words, strict=True):
        answer = truth(word, needed)
        key = reply_key(word)
        rival = earlier.get((key, not answer))
        if rival is not None:
            key = strategy, query.name, "AS"[query.axis], archive_name, bool(fact)
            entry = (strategy, query.name, "AS"[query.axis],
                     "".join(str(i+1) for i in query.survivors),
                     "" if query.anchor is None else query.anchor+1,
                     archive_name, display(fact), *world[rival], int(not answer),
                     *world[panel_id], int(answer))
            witnesses.setdefault(key, entry)
            return
        earlier.setdefault((key, answer), panel_id)


def recall(world, bits, encoded, queries):
    results = []
    witnesses = {}
    for name, codes in encoded.items():
        cells = list(groups(codes).values())
        totals = defaultdict(Counter)
        for query in queries:
            needed = query.needed()
            archives = [(mode, query.archive(mode)) for mode in ("all", "retired")]
            for cell in cells:
                words = tuple(bits[i] for i in cell)
                answers = possible(words, needed)
                for mode, archive in archives:
                    score = totals[query.name, "AS"[query.axis], mode]
                    score["cases"] += len(words)
                    if len(answers) == 1:
                        score["definite_before"] += len(words)
                        continue
                    selected = choose(words, needed, archive)
                    if selected is None:
                        score["open_after"] += len(words)
                        permanent = ambiguous_after_archive(words, needed, archive)
                        score["open_after_all"] += permanent
                        if permanent:
                            save_witness(witnesses, name, mode, query, None, cell, world, words, needed)
                        continue
                    save_witness(witnesses, name, mode, query, selected, cell, world, words, needed)
                    for index in cell:
                        reply = observe(world[index], selected)
                        narrowed = possible(filter_reply(words, selected, reply), needed)
                        require(narrowed == {truth(bits[index], needed)}, (name, mode, query, cell))
                        score["repaired"] += 1
        for (family, axis, mode), score in sorted(totals.items()):
            results.append((name, family, axis, mode, *(score[k] for k in SCORE_FIELDS)))
    return results, witnesses.values()


def transfer(world, bits, codes, spaces, local_ids, queries):
    outputs = []
    examples = {}
    masks = {q: q.needed() for q in queries}
    for first, second in spaces:
        for receiver, donor in ((first, second), (second, first)):
            local = local_ids[receiver.split("_")[0]]
            receiving, teaching = codes[receiver], codes[donor]
            receiving_cells, donor_cells = groups(receiving), groups(teaching)
            incorrect_codes = 0
            mapped_worlds = []
            for members in receiving_cells.values():
                anchor = min(members, key=local.__getitem__)
                for panel in members:
                    if panel == anchor:
                        continue
                    guessed = teaching[anchor]
                    mapped_worlds.append((panel, anchor, guessed))
                    incorrect_codes += guessed != teaching[panel]
            require(len(mapped_worlds) == 656, "held-out correspondence count")
            cases = defaultdict(Counter)
            for panel, anchor, guessed in mapped_worlds:
                reference_worlds = [bits[i] for i in donor_cells[guessed]]
                for question, needed in masks.items():
                    answers = possible(reference_worlds, needed)
                    target = truth(bits[panel], needed)
                    row = cases[question.name]
                    row["cases"] += 1
                    if len(answers) == 2:
                        row["open"] += 1
                    elif target in answers:
                        row["correct"] += 1
                    else:
                        row["false"] += 1
                        examples.setdefault((receiver, donor, question.name),
                            (receiver, donor, question.name, "AS"[question.axis],
                             "".join(str(i+1) for i in question.survivors),
                             "" if question.anchor is None else question.anchor+1,
                             *world[anchor], *world[panel], int(next(iter(answers))), int(target)))
                require(withdrawals(bits[anchor]) == withdrawals(bits[panel]), "old transfer")
            for kind, results in sorted(cases.items()):
                outputs.append((receiver, donor, len(receiving_cells), len(mapped_worlds),
                                incorrect_codes, kind, *(results[k] for k in
                                  ("cases", "correct", "false", "open"))))
    return outputs, examples.values()


def run():
    world = panels()
    require(len(world) == 2704, "world count")
    bits = tuple(facts(panel) for panel in world)
    queries = tuple(arrivals())
    require(len(queries) == 80, "query count")
    encoded, spaces, locals_by_view = make(world)
    check_old(bits, encoded)
    write("encodings.csv", ("author", "source", "list_vertex", "table_vertex", *encoded),
          ((*panel, *(m[i] for m in locals_by_view.values()), *(m[i] for m in encoded.values()))
           for i, panel in enumerate(world)))
    agreements = []
    for a, b in spaces:
        shared, cka, permuted = alignment(encoded[a], encoded[b])
        agreements.append((a, b, shared, str(cka), f"{float(cka):.6f}", str(permuted)))
    write("alignment.csv", ("left", "right", "shared_pairs", "cka", "decimal", "shuffle_mean"), agreements)
    recall_methods = ("list_first", "table_second", "table_both", "archived", "withdrawal")
    results, witnesses = recall(world, bits, {name: encoded[name] for name in recall_methods}, queries)
    write("scores.csv", ("memory", "family", "axis", "archive", *SCORE_FIELDS), results)
    write("witnesses.csv", ("memory", "family", "axis", "kept", "anchor", "archive", "check",
                           "author0", "source0", "answer0", "author1", "source1", "answer1"), witnesses)
    bridges, erroneous = transfer(world, bits, encoded, spaces, locals_by_view, queries)
    write("transfer.csv", ("receiving", "decoder", "anchor_count", "heldout", "wrong_code",
                          "family", "cases", "correct", "wrong", "open"), bridges)
    write("transfer_examples.csv", ("receiving", "decoder", "family", "axis", "kept", "anchor",
                                    "author_anchor", "source_anchor", "author_heldout", "source_heldout",
                                    "answer", "truth"), erroneous)
    for a, b, shared, ratio, decimal, shuffle in agreements:
        print(a, b, "shared pairs", shared, "CKA", decimal, "shuffle mean", shuffle)
    for name in recall_methods:
        for family in ("fresh", "linked"):
            for mode in ("all", "retired"):
                rows = [row[4:] for row in results if row[0:2] == (name, family) and row[3] == mode]
                cases, definite, rechecked, still_open, impossible = map(sum, zip(*rows, strict=True))
                print(name, family, mode, "before",cases-definite, "rechecked",rechecked,
                      "still open",still_open, "open with full archive",impossible)
    for row in bridges:
        print(*row)
