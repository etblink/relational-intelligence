# Aster and the missing check

**What is the smallest observation that rules out one shared rule, even if one reply is wrong?** Four recorded bits suffice. We can then show that a distinction is missing, yet still lack enough evidence to answer one new question.

[Interactive example](results/Aster-context.html) · [Pre-execution plan](PLAN.md) · [Proofs and replay](EVIDENCE.md) · [Earlier Aster study](../aster_meaning/README.md)

## One decision

Six catalogues use two weaving terms. In the [earlier study](../aster_meaning/README.md), a term's behavior depended on just two properties, even and mirror. Here we allow the rule to vary across catalogues. We withhold one response, Q, in a seventh catalogue. Aster receives no labels saying which catalogues use the same rules.

The archive already has a positive count for even. The new catalogue records a positive pleat finding from a different source. The Fold proposal needs evidence for both even and mirror. If pleat **fails** on a specimen with even alone, the pleat finding guarantees mirror. Fold then has support. If pleat **passes** on that specimen, even alone could explain the finding. There is an evidence gap. Q is the pleat test on that specimen.

Consider the same check recorded four times.

| Catalogue | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Q | 0 | 1 | 0 | 1 |

One bad bit could account for the disagreement between 1 and 2. A second disagreement between 3 and 4 survives. With three observations, a shared rule can always fit after at most one correction. [The solver](infer.py) returns an explicit four-cell explanation when the historical record rules out one profile.

## What the distinction buys

The study allowed up to two rules, each specified by four responses. One recorded bit could be wrong anywhere in the history or the new catalogue. The program considered all compatible assignments and returned a decision only when they agreed.

With complete historical records in the two-rule test, Aster detected the need for more than one rule in all **134,400** cases. It resolved the new decision in **121,600** and left **12,800** open. No single-rule control triggered a false alarm. The counts include repeated synthetic placements and error locations.

The difference between detection and prediction is visible in the [collision example](results/collisions.csv) with two differing companion checks. Suppose one rule predicts Q = 0 with companion replies 000 and the other predicts Q = 1 with replies 110. Aster sees 100. Either history could explain those replies with a single error. Even perfect knowledge of both rules cannot settle Q.

When the rules give opposite Q values, reliable transfer for **every** single error requires all three other checks to distinguish the rules in this design. In that case we determined exactly how much historical evidence is needed before seeing the target.

| Historical reading strategy | Additional historical cells | Total cells including six old Q values and three target checks | Correct in the guaranteed class |
|---|---:|---:|---:|
| All available | 18 | 27 | 8,960 / 8,960 |
| Best fixed budget | 12 | 21 | 8,960 / 8,960 |
| Choose after reading the old Q values | **6** | **15** | **8,960 / 8,960** |

The last schedule never uniquely recovered the historical pair of rules from those historical cells alone. It still recovered the withheld decision every time in this class. [Why the two smaller budgets are sharp](EVIDENCE.md#how-much-history-is-needed)

**The limit matters.** A third rule can agree with every target answer we see and reverse Q. Detecting that one rule is insufficient does not establish that two will always suffice. The historical data cannot name the underlying cause.

## Explore and reproduce

Download [Aster-context.html](results/Aster-context.html) and open it offline. Try reversing a reply, viewing the ambiguous target and allowing a third rule. It shows which four observed cells rule out a shared profile.

The solver runs with standard-library Python 3.12. From this directory, try the first three examples, then regenerate the evidence.

```sh
python3 infer.py
python3 infer.py --mode as-is --history 0000 0000 0000 1110 1110 1110 --target '?100'
python3 infer.py --mode as-is --history 0000 0000 0000 0000 0000 0000 --target '?000'
python3 study.py
python3 audit.py
python3 demo.py
```

The replay also reads the earlier [meaning code](../aster_meaning/meaning.py), [prototype](../archive_revision/prototype.py) and [fixture](../archive_revision/archive.json). [Totals](results/totals.csv) · [All cases](results/cases.csv)

Exploratory L1. Exact synthetic comparisons and a separate same-author calculation. No real archive records, independent qualification or gate change. The next question is whether one observation can test a reason for the split without relying on the two-rule assumption.
