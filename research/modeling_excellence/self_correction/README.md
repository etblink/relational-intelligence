# RI-ME-04 · When should the learner correct itself?

21 December 2026 · Exploratory L1 · [Plan](https://github.com/etblink/relational-intelligence/commit/85dfd2637cb527866b044f18372e38afcb505d8e) · [Initial results and follow-up plan](https://github.com/etblink/relational-intelligence/commit/2758422a9f2acfc6701e3a8539ec124f4dfa830e) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

**A learner could recognize that its confidence was unjustified before knowing which interpretation was right.** In the shared-error case, one new answer left the old interpretation possible. A second answer from a separate source ruled it out. Most proposed actions needed neither answer because both plausible teachers already agreed about them.

## What the learner saw

[RI-ME-03](../imperfect_teacher/README.md) gave a synthetic learner 486 earlier choices and four especially informative demonstrations. Two teachers agreed throughout the 486 and strictly disagreed on each of the four. T minimizes expected effort plus the burden on a contributor. X minimizes expected effort plus the larger of that burden and the reviewer's own delay. The learner considers both teachers and 99 other rules. A tie permits either choice.

Suppose T is the teacher and a faulty recording mechanism reverses all four new answers. The record now matches an honest X exactly. Counting each report separately leads to X alone. Knowing the four reports may share one failure leaves T and X possible. No inspection of that record alone can distinguish these two histories.

Consider a later proposal to run check B first. Each check will reject with probability 1/4. Both take one unit of effort. B creates two units of reviewer delay. C creates one unit of contributor burden. The other costs are zero. Both checks are mandatory on acceptance, and a failure stops the review. T favors B and X favors C, each by 1/4 unit of expected cost. The learner must decide whether to object **without using the proposal itself to infer the teacher's priority**.

| Record available after the reversal | Treating every report separately | Allowing one source to alter the four | Response to B under the source model |
|---|---|---|---|
| Old record alone | X | T or X | Withhold judgment |
| First new answer consistent with T | X | T or X | Withhold judgment |
| Second new answer consistent with T | No compatible rule | T | Retract X and accept B |

At the middle step the new answer could be the one bad source. At the last step X would require two bad sources. T still requires only one. Reversing the teacher identities yields the corresponding result. If the two follow-up answers can also fail together, both explanations survive. A learner that assumes they are separate when they share a fault can again select the wrong teacher.

## How often does the distinction matter?

For each of the 8,100 reused situations from [RI-ME-02](../priorities/README.md), assess both possible proposed first actions. Accept if all compatible rules allow the action, challenge if all strictly reject it, otherwise withhold. An empty set signals a model conflict. Permission here means agreement with the modeled objective. It grants no operational authority.

| Teacher behind the reversed record | False challenges if reports counted separately | Costly actions wrongly accepted | Cases paused with source uncertainty |
|---|---:|---:|---:|
| T | 747 | 612 | 1,359 |
| X | 612 | 747 | 1,359 |

Before either follow-up, the two rules agreed on **14,841 of 16,200** proposals, with 8,253 accepted and 6,588 challenged. The remaining 1,359 needed both checks in this particular failure case. No proposal was first resolved by just one check. With the two checks, all decisions agreed with the generating teacher's criterion. These are two separate evaluations of a fixed menu. They do not estimate how often real people make mistakes.

In a broader replay per teacher, we used a clean record, 486 separate reversals of an old answer, 15 nonempty subsets of the four reversed together and two single reversals of a new answer. All **504 histories** retained the true teacher at every prefix under the source model. All identified that teacher after both additions. There were no false challenges or false acceptances by that method. The primary failure above is one of those histories. The counterexamples involving falsely claimed separation fall outside this guarantee.

## Why two new answers are necessary and sufficient

The fault model concerns the origins of reports about a demonstration. These differ from the underlying sources used by B and C inside the task. We retained the assumption that each of the earlier 486 reports can fail separately. We allowed every partition of the selected four into reporting groups. At most one group may give any subset of erroneous answers, and the other groups must report optimal choices. The location of the faulty group is unknown.

Count groups containing a strict disagreement between a teacher and a rival. Two groups can be explained away by assigning one faulty group to each explanation. A third makes a shared history impossible. On all other rows one can choose an action permitted by both. This extends the [one-answer test](../imperfect_teacher/README.md) using the [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md).

Only 5 of 15 partitions already provided three opposing groups for each named teacher against all 100 rivals. Missing provenance means taking the union of compatible rules over all partitions. Treating the four as one group gives exactly this union because it permits every error pattern allowed by any finer partition. It leaves just one opposing group between T and X. One new answer can add at most one, so at least two are needed.

A search over the 482 unused questions found the following first minimum pair. In every new question B tests two fresh sources and C tests one more. Their failure probabilities are 7/16 and 1/4. Entries list B then C. The index uses the [original extra menu](../imperfect_teacher/PLAN.md), starting at zero.

| Question | Effort | Burden | Delay | T chooses | X chooses |
|---|---|---|---|---|---|
| 27 | 2, 1 | 0, 0 | 1, 3 | C | B |
| 54 | 3, 1 | 0, 0 | 1, 3 | C | B |

The minimum distance to a rival reaches three under all 15 partitions. With either question withdrawn, the old batch can support T and the sole new answer can support X. Both histories fit the same record with one fault. [Results](results.json) preserve both collisions and every partition. The minimum applies to the added count with the existing history fixed, not to learning from scratch.

## Stress test · A reporting fault can cross batches

Both selected questions use the same delay format. The [follow-up](SCOPE.md) allows **one** faulty intake batch or **one** faulty delay format across batches. It never allows both at once. Two possible explanations may each invoke a different cause.

Suppose every diagnostic answer says C. T can explain the record by a fault in format (3,1). X can explain it by a fault in format (1,3). Even asking every unused question in those two formats cannot guarantee identification. In general, take T's answers on one format and X's on the other. The 486 earlier choices match either teacher.

For two explanations to fit one history, the rows where they strictly disagree must fit inside the union of two allowed fault sets, one per explanation. This is necessary because each strict disagreement requires some explanation to spend its fault there. It is sufficient because we can select an answer favoring the unaffected explanation at each such row and choose a mutually permitted answer elsewhere. The criterion handles overlapping causes without counting the same report twice.

**Keep question 27 and replace 54 with the following question.** Use a separate intake and a third delay format.

| Question | Effort | Burden | Delay | T chooses | X chooses |
|---|---|---|---|---|---|
| 516 | 2, 1 | 1, 0 | 2, 3 | C | B |

With this pair, no two allowed causes cover the strict disagreements of either teacher with any rival. The intake lower bound still requires two additions. All 24 distinct nonempty reversal patterns on the six diagnostic records permitted by the expanded fault model recovered the right teacher in both directions. This is a post hoc repair. Other shared dependencies could break it. The labels of separate records do not establish that they fail separately.

## Decision for RI

Before correcting someone, check which rival interpretations would reverse the judgment. If none would, proceed within the evidence available. If the judgment depends on a single possible failure, hold it open and seek a check that could not inherit that failure under the stated assumptions. Retract an old interpretation when the new observations exclude it. If all explanations fail, revisit the model, including whether the person's purpose changed.

The learner received the set of possible causes. It did not discover those dependencies or distinguish every change of purpose from bad reporting. The next open question is what evidence about actual provenance justifies treating two observations as separate checks. This connects to the [real shared-generator example in RI-WD-06](../../provenance/shared_origin/README.md).

## Verification

[Primary code](study.py) · [Primary data](results.json) · [Overlap test](format_fault.py) · [Overlap data](format.json) · [Separate calculation](check.py)

The primary implementation imports the earlier cost and case definitions. The separate verifier imports no study scripts. It reconstructs outcome costs, checks all partitions, enumerates candidate pairs in order, replays the histories and checks the proposal counts. Both calculations use the same author and assumptions. The separation proofs allow arbitrary ties. The finite reversal replays start with B on ties. No human or model trials, independent adjudication, formal qualification, LAB-0 or gate changes.

Run from this directory with Python 3.12.16 and assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
python3 -B study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 -B format_fault.py > "$out/format.json"
cmp format.json "$out/format.json"
python3 -B check.py
~~~

T and X have indices 95 and 100. Partition strings give one group digit per report in the original four. Signed answers +1 and −1 mean B and C. Positive gaps favor B, in units of 1/64. Keys list overlap, efforts, burdens and delays. In the transfer counts the first word gives the true judgment and the second gives the learner's judgment. Missing count categories are zero. Fit tables include all fits used in the comparisons, including false-separation controls. The extra format starts at index 486. Local diagnostic indices 0 through 3 are the old batch and 4 and 5 are the two follow-ups.
