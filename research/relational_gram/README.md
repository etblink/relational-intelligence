# When should a learner ask about a relationship?

**13 December 2026 · exploratory L1 study.** A learner can be unsure how its evidence fits together and still know what to conclude. In a finite five-report problem we found **10,130 ambiguous records**. Each allowed two different arrangements of the observed relationships. On 9,746 records both arrangements ruled out support for a claim. The learner needed to distinguish the arrangements on only **384 records**.

The useful step was to work out what each possible answer to a question would change. This saved 96.2% of the extra questions that complete reconstruction would require in that comparison. It assumes access to a specific kind of count. These are exhaustive counts of synthetic records, with no estimate of how often they arise in practice.

## A question that matters

Reports 1 through 4 are active. Report 5 has been withdrawn, but its metadata remains available. A claim needs three active reports that differ on every one of four criteria. Think of checks for a shared author, source, institution or dataset. Each report has one identity per criterion. We care whether two reports match, and we can forget the names of the criteria.

Suppose we can compare only these pairs.

| Reports | Number of criteria they share |
|---|---:|
| 1 and 2 | 2 |
| 2 and 5 | 2 |
| 5 and 3 | 2 |

We also know that **any two rows share exactly one matching criterion**. Reports 2 and 3 therefore match on something through report 5. Report 2 already matches report 1. The only possible supporting triple is 1, 3 and 4.

**Is there a criterion common to all three rows?**

- **Yes.** Reports 1, 2, 5 and 3 all match on that criterion. The last possible triple fails.
- **No.** We can give 1, 3 and 4 distinct identities on every criterion. We can also make 4 match 1 without changing any observation. Support remains uncertain.

Both answers are consistent with every earlier count. In the second case, a learner that announces approval has gone too far. This example relabels the [small witness](transitions.csv) to keep report 5 withdrawn.

## What came from arithmetic tensor geometry?

[ATG-05](https://github.com/etblink/math/blob/1e6ea81fdd58747ce344c538d9abedc1685a9ada/research/hopf-persistence/arithmetic-tensor-geometry/ATG-01-06_EVIDENCE.md) suggested comparing two relationships by summing products over a shared index. We used that operation on binary matches. Each row of the table above has one bit per criterion. The dot product of two rows counts their shared criteria. The table of all such products is the **Gram matrix**.

This gives a test of Incidence Before Identity. Which conclusions survive when we keep the pattern of matches and discard what the criteria were called? It also gives a concrete test of [structural counterfactual inquiry](../../specifications/STRUCTURAL_COUNTERFACTUALS.md). Can the program construct an alternative that fits its memory and check whether that alternative changes the answer?

| Question | Result under exact observations |
|---|---|
| What did the extra information buy for author and source? | Across 2,768,896 assignments paired with observation patterns, retaining how matches line up settled the joint decision in 245,492 more cases than retaining only the individual counts. With all pairs visible the gain was zero. |
| Did we need a full tensor? | For two criteria, a simple grouping gave exactly the same information. One named bit orients the groups if any pair matches on just one criterion. |
| Where do pairwise overlaps fail? | They always recover the exposed structure up to renaming with one, two or three criteria. Four allow two different structures with identical overlaps, even on completely observed data with six reports. |
| Can a program recognize the gap? | For four criteria a direct procedure recovered every exposed structure in 1,420,240 representative inputs. It asked one extra three-way count on 600 inputs. The others required none. |
| Does every gap warrant a question? | The decision test above needed the extra count on 384 of 10,130 ambiguous five-report records. No answer to that extra question established definite support in this test. |

The last two rows use different units. The reconstruction test counts input structures on representative observation graphs. The decision test counts distinct ambiguous records across all labelled five-report graphs with a fixed withdrawal. Each ambiguous record represents two structures. [How the counts fit together](EVIDENCE.md#when-the-decision-needs-a-question).

## Research decision

Keep the compact grouping for two types. For four types, generate the alternatives, test them against the visible evidence, and ask a higher-order question only if the answer matters to the task. If the source cannot answer, retain the uncertainty. Counting each direct question as one does not establish a saving in raw data reads.

The program was given the rule, the possible kinds of relationships and an exact source of counts. It did not discover those assumptions. Our [previous study](../assumption_inquiry/README.md) investigated challenging assumptions together. Here we identified which distinctions an explicit memory can lose. The next useful test is whether a learner can select what to preserve **before** it knows which report will be withdrawn or which question will be asked, under a fixed storage budget. Compare against keeping the named bits and a simple grouping at equal cost.

[Evidence, proofs and replay](EVIDENCE.md) · [Original plan](PLAN.md) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

Same-author exploration. The transfer is a mathematical operation. No conclusion about the physical theory, model performance or general intelligence follows. L1 remains open and HOST-0 paused.
