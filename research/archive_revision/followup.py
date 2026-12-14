"""Probe the relevance of which word was checked and BM25 tie breaking."""
from collections import Counter, defaultdict
from itertools import product

from prototype import (choose, direct_question, investigate, load, readings, scores,
                       snapshot, split)
from search import bm25, covered, tied_choices
from study import OUT, grouped, join, save, tally


def check():
    archive = load()
    base, expanded = readings(archive), readings(archive, synonyms=True)
    extra = tuple(w for w in expanded if w not in base)
    counts, changes = defaultdict(Counter), defaultdict(Counter)
    retrieval = defaultdict(Counter)
    log = []
    switched = []
    for digits in product(".+-", repeat=4):
        packet = "".join(digits)
        table = investigate(archive, packet, expanded)
        original = choose(scores(table, base), True)
        direct = direct_question(packet, original)
        if original != direct:
            switched.append(packet)
        for event in archive["updates"]:
            rows = snapshot(archive, packet, event)
            for name, terms in archive["proposals"].items():
                col = table[event, name]
                record = dict(packet=packet, stage=event, proposal=name, direct=direct)
                for tag, family in (("restricted", base), ("expanded", expanded)):
                    first = grouped(col, split(family, original))
                    second = grouped(col, split(family, direct))
                    record[tag] = join(second)
                    for label, actual in (("ordinary", base), ("extra", extra)):
                        for w in actual:
                            prior, after = first[w.reply(original)], second[w.reply(direct)]
                            truth = col[w].status
                            if (tag, label) == ("restricted", "ordinary"):
                                assert prior == after
                            if tag == "expanded":
                                assert truth in after and truth in prior
                            for mode, result in (("first", prior), ("direct", after)):
                                tally(counts[tag, label, mode], result, truth)
                            old_error = len(prior) == 1 and prior != truth
                            new_error = len(after) == 1 and after != truth
                            stats = changes[tag, label]
                            if old_error and not new_error:
                                stats["wrong_to_right" if len(after) == 1 else "wrong_to_open"] += 1
                            if new_error and not old_error:
                                stats["new_wrong"] += 1
                for bit, sign in enumerate(("+", "-")):
                    allowed = tied_choices(rows, archive["motif"], terms, bit)
                    ranked = bm25(rows, archive["motif"], terms, bit)
                    assert tuple(sorted(ranked)) in allowed
                    c = retrieval[sign]
                    bounds = []
                    for w in base:
                        proofs = col[w][bit]
                        hits = [covered(ids, proofs) for ids in allowed]
                        c["eligible"] += bool(proofs)
                        c["lower"] += all(hits)
                        c["ordered"] += covered(ranked, proofs)
                        c["upper"] += any(hits)
                        bounds.append("1" if all(hits) else "?" if any(hits) else "0")
                    record["support" if not bit else "opposition"] = "".join(bounds)
                log.append(record)
    save("direct.csv", log)
    out = [f"Switched {len(switched)} packets: {' '.join(switched)}", "Correct / unresolved / wrong"]
    for (tag, label, mode), c in sorted(counts.items()):
        out.append(f"{tag:10} {label:8} {mode:6} {c['right']:5} {c['open']:5} {c['wrong']:5}")
    for key, c in sorted(changes.items()):
        out.append(f"{key} wrong to right {c['wrong_to_right']}, wrong to open "
                   f"{c['wrong_to_open']}, new wrong {c['new_wrong']}")
    for sign, c in retrieval.items():
        out.append(f"BM25 {sign} {dict(c)}")
    result = "\n".join(out) + "\n"
    (OUT / "followup.txt").write_text(result)
    print(result, end="")


if __name__ == "__main__":
    check()
