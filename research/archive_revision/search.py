"""Return up to two active record IDs. No access to the actual interpretation."""
from collections import Counter
from itertools import combinations
from math import log
import re


def text_scores(rows, motif, terms, bit):
    def tokens(s):
        return re.findall(r"[a-z]+", s.lower())

    words = {"+": "positive", "-": "adverse"}
    docs = {rid: Counter(tokens(row["text"] + " " + words[row["sign"]]))
            for rid, row in rows.items()}
    query = tokens(" ".join((motif, *terms, ("positive", "adverse")[bit])))
    n = len(docs)
    avg = sum(d.total() for d in docs.values()) / n
    df = {t: sum(t in d for d in docs.values()) for t in query}
    scores = {}
    for rid, doc in docs.items():
        norm = 1.2 * (0.25 + 0.75 * doc.total() / avg)
        scores[rid] = sum(log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
                          * doc[t] * 2.2 / (doc[t] + norm) for t in query)
    return scores


def bm25(rows, motif, terms, bit):
    scores = text_scores(rows, motif, terms, bit)
    return tuple(sorted(scores, key=lambda rid: (-scores[rid], rid))[:2])


def tied_choices(rows, motif, terms, bit):
    scores = text_scores(rows, motif, terms, bit)
    k = min(2, len(rows))
    cutoff = sorted(scores.values(), reverse=True)[k-1]
    forced = {rid for rid in scores if scores[rid] > cutoff}
    tied = sorted(rid for rid in scores if scores[rid] == cutoff)
    return [tuple(sorted(forced.union(rest))) for rest in combinations(tied, k-len(forced))]


def covered(ids, witnesses):
    return any(all(r in ids for r in proof) for proof in witnesses)


def pick(rows, column, possible, bit):
    """Optimize a separate two-record request for each polarity."""
    pairs = combinations(sorted(rows), min(2, len(rows)))
    return max(pairs, key=lambda ids: sum(covered(ids, column[w][bit]) for w in possible))
