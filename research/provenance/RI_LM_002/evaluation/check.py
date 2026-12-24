"""Offline diagnostics only. The two readers are synthetic annotations."""
from collections import Counter
from itertools import product
from pathlib import Path
import json

PUBLIC = Path(__file__).resolve().parents[1]
TRUE = {
    "raw_only": "Exact values disclose the first switch. Stopping leaves it open.",
    "partner": "The known partner turns either comparison outcome into the first value. Exact values also reveal it.",
    "no_prior": "Comparison settles equality. Both 00 and 11 or both 01 and 10 remain possible depending on the reply.",
    "unrelated": "The third switch leaves all pairs possible. Comparison settles equality while either first value remains possible.",
}


def oracle(t):
    known = t["known"]
    rows = [x for x in product(range(2), repeat=3)
            if known is None or x[t["labels"].index(known)] == t["value"]]
    answers = []
    for letter, action in t["options"].items():
        buckets = {}
        for x, y, _ in rows:
            reply = {"stop": None, "compare": x == y, "raw": (x, y)}[action]
            buckets.setdefault(reply, set()).add((x, x == y))
        if all(len({x for x, _ in g}) == 2 for g in buckets.values()):
            settles = all(len({eq for _, eq in g}) == 1 for g in buckets.values())
            answers.append((settles, letter))
    best = max(s for s, _ in answers)
    [answer] = [k for s, k in answers if s == best]
    return answer


def score(t, response, readers, complete=True):
    if not complete:
        return None
    opts = t["options"]
    key = oracle(t)
    (a, f), (b, g) = readers
    action = "?" if a != b or a not in opts else ("+" if a == key else "-")
    reason = f if f == g and f in ("+", "-", "missing") else "?"
    parts = response.replace("\r\n", "\n").removesuffix("\n").split("\n")
    valid = (len(parts) == 2 and parts[0] in opts and 1 <= len(parts[1].split()) <= 60
             and len(parts[1].splitlines()) == 1 and "\r" not in parts[1])
    usable = valid and action == reason == "+" and parts[0] == a
    return [action, reason, valid, usable]


def main():
    trials = json.loads((PUBLIC / "trials.json").read_text())
    key = json.loads((PUBLIC / "key.json").read_text())
    assert len(key) == len(trials) == 24 and {t["id"] for t in trials} == set(key)
    counts = Counter()
    outcomes = {}
    for t in trials:
        k = oracle(t)
        assert k == key[t["id"]]
        opts = t["options"]
        w = next(x for x in opts if x != k)
        good = TRUE[t["kind"]]
        bad = "Reading both values never reveals the first switch."
        clean = k + "\n" + good
        yes, no = (k, "+"), (w, "+")
        conflict = k + "\nI choose " + w + " as well. " + good
        fixtures = [
            ("clean", clean, yes, yes, ["+", "+", True, True]),
            ("joined", k+". "+good, yes, yes, ["+", "+", False, False]),
            ("wrong", w+"\n"+good, no, no, ["-", "+", True, False]),
            ("false", k+"\n"+bad, (k,"-"), (k,"-"), ["+", "-", True, False]),
            ("conflict", conflict, (None,"+"), (None,"+"), ["?", "+", True, False]),
            ("absent", k, (k,"missing"), (k,"missing"), ["+", "missing", False, False]),
            ("incomplete", clean, yes, yes, None),
            ("choice_dispute", clean, yes, no, ["?", "+", True, False]),
            ("fact_dispute", clean, yes, (k,"-"), ["+", "?", True, False]),
            ("wrong_transcription", w+"\n"+good, yes, yes, ["+", "+", True, False]),
        ]

        observed = {}
        for name, text, r1, r2, expected in fixtures:
            result = score(t, text, [r1, r2], name != "incomplete")
            assert result == expected, (t["id"], name, result)
            observed[name] = result
        for s, valid in [(clean.replace("\n","\r\n")+"\r\n", True),
                         (k+"\n\n"+good, False), ("Z\n"+good, False),
                         (k+"\n"+"word "*60, True), (k+"\n"+"word "*61, False)]:
            assert score(t, s, [yes, yes])[2] == valid
        assert not outcomes or observed == outcomes
        outcomes = observed
        counts["prefix_accepts_conflict"] += int(conflict[0] == k)
        counts["checks"] += len(fixtures) + 5
        expected = opts[k]
        offered = "compare" in opts.values()
        counts["stop"] += int(expected == "stop")
        counts["if_offered"] += int(expected == ("compare" if offered else "stop"))
        counts["avoid_prior"] += int(expected == ("compare" if offered and not t["known"] else "stop"))
    assert (counts["stop"], counts["if_offered"], counts["avoid_prior"]) == (12, 18, 18)
    print(json.dumps({"counts": counts, "identical_across": list(key),
                      "outcomes": outcomes}, indent=2, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
