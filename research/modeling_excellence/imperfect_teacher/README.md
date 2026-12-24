# RI-ME-03 · Can a learner recognize a teacher's mistake?

21 December 2026 · Exploratory L1 · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/e1c3e8a1d5dbeba6102189b7a9cb2b465a726af9) · [First results and scope check](https://github.com/etblink/relational-intelligence/commit/4888c533d05e41c07fb6b2a3d788e2956032f34d) · [Gate](https://github.com/etblink/relational-intelligence/issues/28)

**Yes, under a specific error bound.** Four additional choices let a learner identify either of two synthetic teachers among 101 possible rules, even when one earlier choice was costly and ties could go either way. Four was the minimum for this guarantee. When one common cause reversed the four new answers together, the learner confidently chose the wrong rule in both directions.

The learner evaluated consistency with a teacher's own criterion. The study supplies the possible priorities and the structure of the task. It cannot tell why an individual acted, establish a moral standard or show that a learner acquired a value autonomously.

## An example where disagreement should wait

The [previous study](../priorities/README.md) found two rules that agreed on all 486 demonstrations. For a check with private effort e, burden on a contributor h and reviewer delay t, the two teachers minimize expected total cost.

- **T** counts effort plus contributor burden, e + h.
- **X** counts effort plus whichever is larger, e + max(h,t).

Check A has passed. B and C are both required for acceptance. Stop on the first failure. In this example both remaining checks depend on the same single unresolved source, which fails with probability 1/4. Each costs one unit of effort. B causes two units of waiting and zero contributor burden. C causes zero waiting and one unit of burden.

| Teacher | Expected cost if B first | Expected cost if C first | Preferred order |
|---|---:|---:|---|
| T | 2.50 | 2.75 | B first |
| X | 4.50 | 4.25 | C first |

If the teacher now chooses B, the old record supports two opposite judgments. Under T, B is strictly better. Under X, it wastes a quarter unit in expectation. A learner should ask for a distinguishing demonstration before correcting the teacher. Both orders yield the same final acceptance or rejection on every outcome.

## Four new demonstrations

The other 99 candidate rules come from [RI-ME-02](../priorities/PLAN.md). They vary how a reviewer interprets source overlap and how much they weight burden and waiting. Each remaining check fails when any of its previously untested independent sources fails. In the four selected cases B checks two fresh sources and C checks a third. Failure probabilities are 7/16 and 1/4. Each table entry for effort, burden and delay gives the values for B and C in that order.

| Added question | Effort | Burden | Delay | T first | X first |
|---|---|---|---|---|---|
| 1 | 1, 1 | 1, 0 | 1, 3 | C | B |
| 2 | 2, 1 | 2, 0 | 1, 3 | C | B |
| 3 | 3, 1 | 2, 0 | 1, 3 | C | B |
| 4 | 3, 1 | 2, 2 | 3, 1 | B | C |

One mistake means at most one **strictly more costly** choice in the entire 490-choice record. There is no limit on choosing the less familiar action on a tie. The learner keeps every candidate for which the history fits this allowance. For a later proposed action, it challenges only if all surviving candidates strictly prefer the alternative, accepts if they all allow the action, and otherwise withholds judgment. An empty set means the assumptions conflict with the history. The proposed action is never used to fit the rule that judges it.

### Why three cannot do the job

Two rules can explain the same history with up to one mistake each if they strictly oppose each other on at most two questions. Split those disagreements between them and use any common optimal action elsewhere. At three strict oppositions, at least one rule would need two mistakes. This is a finite version of [witness sufficiency](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) with the [one-error allowance](../../provenance/assumption_diagnosis/README.md) applied to sets of permitted actions.

T and X have zero strict oppositions on the old menu. Any three-question solution would therefore have to separate them on all three questions. Now consider rule 91, which counts e + 3h/4 + t/4 and uses the same conditional risks. It has only one old strict opposition with each teacher. It needs two new oppositions with each, four in total. On a question where T and X disagree, rule 91 can strictly oppose at most one. Three questions cannot provide four oppositions. The displayed four reach the required distance against every rival for each teacher. Removing any one admits a shared history with a rival, preserved in [results.json](results.json).

This is a fixed design for two named teachers against the whole family. It does not guarantee identification of every possible pair among all 101 rules. The original 486 demonstrations are treated as available. Only the number of additional demonstrations is minimized.

## What happened when the teacher made a mistake?

For each teacher we kept the clean record and reversed every answer separately, starting from B on ties. On the original record all 448 costly reversals were located and all 38 tie reversals were cleared. T and X still could not be distinguished. They agree about the old mistakes. On the augmented record, **452 costly reversals were located and 38 tie reversals were cleared per teacher**, with the right teacher uniquely identified. Arbitrary tie choices are covered by the strict-opposition argument above.

The later evaluation reuses the 8,100 cases of RI-ME-02. These were excluded from demonstration selection. Both possible first actions were evaluated separately, yielding 16,200 proposals per teacher. This counts potential actions, not observations of how frequently a real teacher errs.

| Teacher and decision method | Costly proposals challenged | False challenges | Costly proposals accepted | Judgment withheld |
|---|---:|---:|---:|---:|
| T, copy T's usual choice | 7,200 / 7,200 | 900 | 0 | 0 |
| T, old history | 6,588 / 7,200 | 0 | 0 | 1,359 |
| T, four added demonstrations | 7,200 / 7,200 | 0 | 0 | 0 |
| X, copy T's usual choice | 6,777 / 7,335 | 1,323 | 558 | 0 |
| X, old history | 6,588 / 7,335 | 0 | 0 | 1,359 |
| X, four added demonstrations | 7,335 / 7,335 | 0 | 0 | 0 |

All 900 false challenges against T were harmless ties. Against X the baseline challenged 765 ties and 558 strictly better actions. The old record left 612 costly actions unresolved under T and 747 under X. Adding the four questions resolved the ambiguity for both teachers within the supplied family. The augmented scores follow from identifying the rule and applying the same cost definitions to complete cases. They provide an implementation check, not independent evidence of general intelligence.

## Failure boundary

**Two costly choices can provoke a false correction.** The archived record in [controls.two_errors](results.json) is compatible with T if two errors are allowed. With a one-error limit the learner retains only rules 90 and 91. Consider the proposed order C first when B uses sources 2 and 3, C uses 2, efforts are (1,2), burdens (3,0) and delays (0,2). T prefers C by 1/8 unit. Both surviving rules reject C. The incorrect allowance turns a better decision into an apparent mistake.

**More examples of the same kind can be insufficient.** In the [post hoc check](BOUNDARY.md), even all 972 planned records separate T from rule 90, which uses e + 3h/4, on just four strict oppositions. Split those four and the same record fits either rule with two errors. The correct conclusion is uncertainty. Increasing B's burden beyond the training range to three in a new case with three fresh sources, efforts (1,2), burdens (3,0) and zero delays gives a fifth opposition. The minimum distance to either named teacher from all its rivals then reaches five, enough for two errors. This repairs the full menu with one additional question. The burden-three contrast was chosen after seeing the failure and resembles the later counterexample. This is a diagnostic repair, not a fresh transfer trial.

**A shared cause defeats the count.** Reversing all four selected choices together leaves exactly the other teacher, with zero apparent errors. This is one possible common failure affecting four records. It violates the one-choice bound even if it has only one cause. As [RI-WD-06](../../provenance/shared_origin/README.md) warns, credibility depends on what can fail together. The new questions also all use fresh sources and unusually asymmetric delays. A teacher changing priorities specifically in such settings could be mistaken for a different stable teacher.

**Decision.** Retain the alternatives that could explain a disagreement, the cost of changing course, the evidence for the error bound and which observations may share a cause. In an actual handoff, ask whether the objective, circumstances or source reliability changed before alleging a mistake. The next research question is whether demonstrations from different sources can protect the learner against one shared failure without assuming that each record is independent.

## Reproduction and evidence

[Protocol](PLAN.md) · [Primary calculation](study.py) · [First results](results.json) · [Scope calculation](boundary.py) · [Boundary results](boundary.json) · [Second implementation](check.py)

The primary code imports the earlier study's definitions. It uses exact integer cost differences and a dynamic program over missing strict oppositions. The separate verifier enumerates joint outcomes of the three unresolved sources, derives the preference sets, checks the lower bound, reconstructs the flipped records, validates the collision witnesses and recomputes both transfer tables. It imports no study code. Same author and shared premises. No independent review, model experiment, human trial, LAB-0 execution, Lean qualification or gate change.

Run here with Python 3.12.16 and assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
python3 -B study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 -B boundary.py > "$out/boundary.json"
cmp boundary.json "$out/boundary.json"
python3 -B check.py
~~~

Indices are zero-based. T is 95 in the [predecessor's hypothesis list](../priorities/results.json), X is 100. New menu indices 3, 33, 60 and 305 are relative to its start. The selected record appends those rows to the 486 old ones. Deletion witnesses number the shortened record after removal. Keys list B's overlap with A, then effort, burden and delay in B,C pairs. Signed gaps are C-first cost minus B-first cost in units of 1/64. Positive favors B. The decision tables count a proposal once across all single-flip histories when the judgment is the same. Missing count categories are zero.
