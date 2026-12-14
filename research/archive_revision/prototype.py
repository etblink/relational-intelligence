"""Revision of an evidence ledger under several possible translations."""
from dataclasses import dataclass
from itertools import combinations, product
import json
from pathlib import Path
from typing import NamedTuple

QUESTIONS = ("music", "weaving", "origin")
NAMES = dict(G="gap", S="support", O="opposition", C="conflict")


def load():
    return json.loads(Path(__file__).with_name("archive.json").read_text())


def snapshot(archive, packet, stage):
    """Replay the requested branch. Keep older versions and exclude non-evidence."""
    if len(packet) != 4 or set(packet) - set(".+-"):
        raise ValueError("packet must give four entries from . + -")
    rows = list(archive["old"])
    if stage != "old":
        signs = dict(zip(("M1", "M2", "W1", "W2"), packet))
        rows.extend(dict(r, sign=signs[r["id"]]) for r in archive["imports"]
                    if signs[r["id"]] != ".")
        rows.extend(archive["extras"])
    if stage not in ("old", "now"):
        edit = archive["updates"][stage]
        rows = [r for r in rows if r["id"] != edit["withdraw"]]
        if "replacement" in edit:
            rows.append(edit["replacement"])
    return {r["id"]: r for r in sorted(rows, key=lambda r: r["id"])
            if r["kind"] == "finding" and r["object"] == archive["motif"]}


def glossaries(card, synonyms):
    """Match incidences on the shared specimen, in the order of the card."""
    terms = tuple(card["local"])
    choices = [[role for role, bit in card["geometry"].items()
                if bit == card["local"][term]] for term in terms]
    for assignment in product(*choices):
        if synonyms or len(set(assignment)) == len(assignment):
            yield tuple(zip(terms, assignment))


@dataclass(frozen=True)
class Reading:
    music: tuple
    weaving: tuple
    shared: bool

    def reply(self, check):
        if check == "origin":
            return "shared" if self.shared else "separate"
        index = int(check.endswith("2"))
        return getattr(self, check.removesuffix("2"))[index][1]

    def decode(self, record):
        source, term = record["origin"], record["term"]
        if source in ("music", "weaving"):
            term = dict(getattr(self, source))[term]
            if self.shared:
                source = "joint"
        return term, source

    def code(self):
        letters = "".join(role[0].upper() for _, role in self.music + self.weaving)
        return letters + str(int(self.shared))


def readings(archive, synonyms=False):
    cards = archive["cards"]
    return tuple(Reading(m, w, b) for m, w, b in product(
        glossaries(cards["music"], synonyms),
        glossaries(cards["weaving"], synonyms), (False, True)))


def split(possible, question):
    groups = {}
    for w in possible:
        key = w.reply(question) if question else "unasked"
        groups.setdefault(key, []).append(w)
    # Serialize answers in the same order even if the first reading changes.
    order = ("return", "even", "mirror", "separate", "shared", "unasked")
    return {key: tuple(groups[key]) for key in sorted(groups, key=order.index)}


class Proofs(NamedTuple):
    support: frozenset
    opposition: frozenset

    @property
    def status(self):
        return "GSOC"[bool(self.support) + 2 * bool(self.opposition)]


def evaluate(records, reading, proposals):
    positive, adverse = {}, {}
    for rid, row in records.items():
        term, origin = reading.decode(row)
        if row["sign"] == "+":
            positive.setdefault(term, []).append((rid, origin))
        else:
            adverse.setdefault(term, set()).add((rid,))
    result = {}
    for name, (left, right) in proposals.items():
        pairs = frozenset(tuple(sorted((a, b)))
                          for a, x in positive.get(left, ())
                          for b, y in positive.get(right, ()) if x != y)
        negatives = frozenset(adverse.get(left, set()) | adverse.get(right, set()))
        result[name] = Proofs(pairs, negatives)
    return result


def investigate(archive, packet, possible):
    """Build every branch before any actual reply or edit is known."""
    table = {}
    for stage in ("old", "now", *archive["updates"]):
        rows = snapshot(archive, packet, stage)
        columns = {name: {} for name in archive["proposals"]}
        for w in possible:
            for name, proofs in evaluate(rows, w, archive["proposals"]).items():
                columns[name][w] = proofs
        for name, column in columns.items():
            table[stage, name] = column
    return table


def statuses(column, possible):
    if not possible:
        raise ValueError("no compatible interpretation")
    return "".join(sorted({column[w].status for w in possible}))


def direct_question(packet, q):
    """Ask about the surviving word if just the second slot was filled."""
    if q in ("music", "weaving"):
        offset = 0 if q == "music" else 2
        if packet[offset] == "." and packet[offset + 1] != ".":
            return q + "2"
    return q


def fixed_rule(archive, rows, required, question, reply):
    """Local baseline. No joint readings. Only the original three checks."""
    meanings = {}
    for field, card in archive["cards"].items():
        for index, (word, bit) in enumerate(card["local"].items()):
            roles = {r for r, value in card["geometry"].items() if value == bit}
            if question == field:
                roles = roles - {reply} if index else {reply}
            meanings[word] = roles
    pos, neg = [], []
    for r in rows.values():
        roles = meanings.get(r["term"], {r["term"]})
        if r["sign"] == "+":
            pos.append((roles, r["origin"]))
        else:
            neg.append({role in required for role in roles})
    pairs = []
    for (a, x), (b, y) in combinations(pos, 2):
        if x == y:
            continue
        distinct = {True}
        if {x, y} == {"music", "weaving"}:
            distinct = {reply == "separate"} if question == "origin" else {False, True}
        pairs.append({d and {u, v} == set(required)
                      for u, v, d in product(a, b, distinct)})
    bits = 0
    for i, tests in enumerate((pairs, neg)):
        if {True} in tests:
            bits += 1 << i
        elif any(True in t for t in tests):
            return "?"
    return "GSOC"[bits]


def scores(table, possible):
    """Count settled (reading, proposal) pairs now and over prospective edits."""
    result = {}
    for q in QUESTIONS:
        now = future = 0
        for group in split(possible, q).values():
            for (stage, _), column in table.items():
                if stage == "old" or len(statuses(column, group)) > 1:
                    continue
                if stage == "now":
                    now += len(group)
                else:
                    future += len(group)
        result[q] = (now, future)
    return result


def choose(values, future_first):
    return max(QUESTIONS, key=lambda q: values[q][::-1] if future_first else values[q])
