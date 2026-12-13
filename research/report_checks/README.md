# What can a learner keep when a report might be wrong?

**12 December 2026 · exploratory L1 study.** We found 384 synthetic panels where a learner can be certain that **some pair of reviewers exhibits a particular relationship**, even though no particular pair is guaranteed to exhibit it. The result survives arbitrary reversals of every reviewer's pass/fail convention and any number of copying mistakes confined to one reviewer.

## A relationship with uncertain participants

A diagnostic review has two authors citing one source. A pass ordinarily indicates the distinct-author standard A. A failure indicates the distinct-source standard S. Suppose the following decisions are recorded. The learner cannot inspect the top-left entry.

| Reviewer | Topic 0 | Topic 1 | Topic 2 | Topic 3 |
|---|---|---|---|---|
| 0 | Hidden | S | S | S |
| 1 | S | A | A | S |
| 2 | A | S | A | S |
| 3 | A | A | S | S |

Compare reviewers 1 and 2. Across the four topics, they give SA, AS, AA and SS. Every possible pair occurs once. Reviewers 1 and 3 do the same, as do 2 and 3.

If one reviewer has unreliable records, two of the three complete reviewers remain. Reversing the convention of either just permutes the four combinations. Yet for **any** named pair, a single copied bit can destroy that pair's coverage. The learner can keep the relationship without assigning it to any particular pair.

The learner built its [old explanation](../continued_inquiry/README.md), called P, from 128 earlier projects. A topic profile lists all reviewers’ answers on one topic. P never permits four distinct topic profiles. A pair exhibiting all four combinations requires four distinct topic profiles. Under our assumption that selecting, reordering and repeating whole profiles preserves permission, this gives a reusable new pattern.

### A counting rule for any number of reviewers

Keep four binary topics. Each fully observed reviewer with two As and two Ss splits the topics into two pairs. Ignore which side is called A. There are three possible partitions. Count how many reviewers exhibit each partition.

**The smallest number of reviewers whose records could be changed to erase every witness is the sum of the three counts minus the largest count.** The example has counts 1, 1, 1. Two reviewers would need to be affected.

The [proof and boundary cases](EVIDENCE.md#why-the-counting-rule-works) cover any finite number of reviewers. [Direct comparison](transfer.txt) checked 12,870 multisets through eight reviewers. The learner's search found the pattern in the small domain. We derived the general counting rule afterward.

## How to investigate a contradiction

The main experiment allowed two simultaneous problems. One visible response could be copied incorrectly. One reviewer could use a reversed convention. A reliable source comparison checks a specific entry against the original. A separate reliable calibration checks a specific reviewer's convention. The true project can also violate P.

Out of 32,768 possible recorded panels, 30,504 appeared to conflict with P.

- **10,632** still conflicted under every allowed correction. No recheck was needed to establish the conflict.
- **6,876** could fit P only if both kinds of mistake had occurred. Investigating them as mutually exclusive causes would give a false sense of certainty on those records.
- **384 of the 10,632** already established a specific new minimal pattern under every correction and both hidden answers. All 384 had the structure illustrated above.

In one [worked example](EVIDENCE.md#choosing-what-to-check), five combinations of mistakes could restore a fit. All five involved one of just two entries. Checking those two original sources could settle the disagreement without calibrating anyone if both entries were correctly copied.

## The cost of checking

We evaluated all 32,768 recorded panels under all 80 fault settings, including no faults. The fifteen initial reports were already available. The figures count additional checks. All methods below settle whether the corrected *visible* record conflicts with P.

| Check strategy | Mean extra checks with equal setting weights |
|---|---:|
| Identify both fault locations completely, including their absence | 11.24 |
| Best fixed set per recorded panel | 5.20 |
| Choose which channel to resolve fully first | 4.00 |
| Choose each next check from the remaining alternatives | **2.23** |

All 2,621,440 settings gave the correct visible verdict with the adaptive strategy. Its worst case was 19 checks. Equal weighting gives 75% of the settings to simultaneous faults. In a separate scenario with independent 1% error rates per channel, optimizing for those rates gave **2.47** checks on average. These are constructed comparisons, with no estimate of real error rates.

## Finding a conflict and learning from it

On 29,712 clean recorded conflicts, the learner could establish a particular new minimal pattern despite the hidden entry. A minimal pattern falls outside P and returns to P when any one of its rows or columns is removed. It was never told that these records were clean.

| Evidence required on those same panels | Mean minimum checks along a clean path |
|---|---:|
| Establish that the old explanation fails | 1.62 |
| Establish at least one particular pattern to retain | 8.02 |

For another 792 clean conflicts, even resolving both fault channels left the hidden entry decisive for which new pattern could be named. The evidence still supports withdrawing the old explanation on those projects.

The practical consequence is to keep separate records of a failed explanation and the positive relationship that can replace part of it. We have not established that one new template fully explains the project. A next test is whether carrying these warranted patterns forward improves decisions on later projects, including after a source correction.

[Methods, limitations and reproducibility](EVIDENCE.md) · [Original plan](PLAN.md) · [Fault weights](WEIGHTS.md) · [Retention](RETENTION.md) · [Uncertain participants](WITNESS.md) · [Transfer test](TRANSFER.md). Same-author checks only. L1 remains open.
