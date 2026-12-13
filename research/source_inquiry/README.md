# When should a learner challenge its own explanation?

**13 December 2026 · exploratory L1 study.** A learner predicted S on the assumption that several projects shared a source. It chose which entries to read on two new projects. **The ninth observation ruled out the explanation. The eighteenth ruled out S.** Until then A and S both remained possible under a broader rule. The learner never inspected the answer it was trying to predict.

This is a small, designed test of [Structural Counterfactual Capacity](../../specifications/STRUCTURAL_COUNTERFACTUALS.md). We supplied the rival rules and the available actions. The program selected questions and computed which conclusions the replies justified.

## The assumption at stake

A project is a table of review decisions. A means distinct authors are required. S means distinct sources are required. Two authors citing the same source pass A and fail S.

A project can select, reorder or repeat rows and columns from a single earlier table. We retained the [old archive](../decision_inquiry/archive.csv) and 160 possible source tables from the [preceding study](../linked_projects/README.md). We tested two explanations.

- **H1** allows the archive plus one common source table for all later projects.
- **H2** allows the archive plus up to two source tables. Each project still uses just one table.

These refer to how many tables are sufficient to explain the data. Matching a table cannot identify a physical origin. In the previous study H1 settled 834,120 decisions that were uncertain if the projects could draw on different sources. We revisited all of them.

## A revision from ordinary decisions

Here is one case found by the search. Each three-letter string gives one reviewer's answers across three topics. Initially the learner sees B. It can inspect C and D one entry at a time. Their complete contents are shown here for the reader.

| Project | Reviewer 0 | Reviewer 1 | Reviewer 2 |
|---|---|---|---|
| B | SAS | ASS | SSS |
| C | SSA | SAS | ASS |
| D | AAA | ASA | AAS |

The target project has a missing decision.

| Reviewer | Topic 0 | Topic 1 | Topic 2 | Topic 3 |
|---|---|---|---|---|
| 0 | **?** | A | A | A |
| 1 | A | S | A | A |
| 2 | S | A | S | S |
| 3 | A | S | S | S |

Under H1, B and the visible target permit only S. Before treating that prediction as reliable the learner checks what would follow under H2. The counts below refer to compatible source pairs, including using the same table twice. They are possibilities with no probability attached. A pair can support both answers.

| Evidence seen | H1 | Pairs allowing S | Pairs allowing A | Warranted under H2 |
|---|---|---:|---:|---|
| B and the visible target | S | 319 | 516 | Undecided |
| After 9 reads, C complete | Ruled out | 104 | 392 | Undecided |
| After 18 reads, D complete | Ruled out | 0 | 64 | **A** |

**Why the answer changed.** No candidate source can produce both C and D. No candidate can produce C together with the S completion, or D together with the S completion. None of these three tables is historical. Keeping S would need three separate sources. A still fits with two. [Actual questions](trace.csv) · [Source choices and maps](witness.txt).

That limit matters. A third source would make S possible again. We supplied the two-source upper bound. The observations alone cannot establish it.

## How much inquiry was useful?

We held B and the visible target fixed and tested every one of the 262,144 ordered pairs of new three-by-three projects. The learner had to reach the same conclusion about H1 and the possible answers under H2 as reading all 18 decisions would give. Each strategy stopped when further observations could no longer change that classification.

| Strategy | Mean decisions read | Worst case |
|---|---:|---:|
| Read rows in order, stopping early | 14.89 | 18 |
| Best fixed order, stopping early | 14.53 | 18 |
| Choose each next entry from earlier replies | **11.66** | 18 |

The adaptive strategy used 19.77% fewer observations than the best fixed order. It matched the full classification in every case. H1 failed in 108,480 cases. Only **216** justified reversing the original answer. The other 108,264 left the answer open. [Cost argument and checks](EVIDENCE.md#how-the-learner-chose-entries).

Across the larger set of 834,120 predictions, one additional ordinary project could never force a reversal. The original answer already fits one source together with B. A second source is free to explain the entire new project. [Minimum evidence for reversal](EVIDENCE.md#how-much-positive-evidence-can-reverse-an-answer).

## Choosing what to question

We separately tested a stronger form of inquiry that gives a reliable yes or no about whether a small pattern is possible. On **569,520 of 834,120 inputs**, no single question was best for both exposing a faulty explanation and determining the answer. One [two-question example](EVIDENCE.md#four-outcomes-from-two-questions) includes all four outcomes. The learner can retain the explanation and answer, reject the explanation while retaining the answer, reject it and abstain, or reject it and reverse the answer.

Even all twelve pattern checks can leave two worlds with identical replies and opposite correct decisions. We preserved a [concrete collision](EVIDENCE.md#when-even-all-twelve-checks-fail).

## Design consequence

Track the status of the explanation separately from the status of each prediction. Choose questions with a stated purpose. If the evidence eliminates a premise, recompute the consequences under the surviving alternatives. Sometimes that warrants a correction. Sometimes it only warrants uncertainty.

The next research question is whether the learner can construct an alternative explanation from the observed incompatibilities, and identify what evidence would distinguish it from a data error. Here it was given both alternatives and a reliable observation channel. No claim of general reasoning ability, causal identification or independent qualification follows.

[Methods, limitations and replay](EVIDENCE.md) · [Initial plan](PLAN.md) · [Ordinary observations](OBSERVATION.md) · [Reversal search](REVERSAL.md) · [Two-report study](SEQUENCE.md). L1 remains open.
