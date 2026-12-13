# Learning what to ask from past decisions

**12 December 2026 · exploratory L1 study.** A learner built two competing explanations from an archive of pass and fail decisions. It then chose which decisions to observe on a new project. **Ten adaptive observations always exposed an exception in the constructed comparison. Any fixed schedule needed fifteen for the same guarantee.** Finding the exception still left open what the learner should retain.

## What changed

In the [preceding study](../distinction_induction/README.md), a teacher judged hypothetical panels. Here the learner only sees outcomes of [diagnostic reviews](../rule_transfer/README.md). Two authors cite one source. A pass reveals the distinct-author rule A. A failure reveals the distinct-source rule S. Both outcomes are examples of what actually happened in the synthetic world.

The [archive](archive.csv) contains 128 projects with six decisions each. We supplied the idea that selecting, reordering and repeating whole reviewer or topic profiles preserves a possible arrangement. The learner used that rule to construct two explanations for four reviewers and four topics.

- **P** permits exactly what the history generates. Its last increase in coverage came on project 24. It generated the same 2,536 tables as the previous study's expanded policy.
- **Q** is the broadest extension that obeys the same structural assumption and leaves every one-missing-entry prediction unchanged on P's records. The learner constructed it by excluding additions that would change an answer, then tracing the consequences of those exclusions. This recovered the earlier 432 additional tables exactly. No list of exceptions was supplied.

The choice to look for a rival invisible to that particular test was ours. The archive alone cannot prove that P or Q is the true policy. Even the policy that allows every table fits the archive.

## Choosing the next observation

On a new project the learner can request decisions one at a time, always leaving reviewer 0 on topic 0 hidden. The task is to rule out P whenever the project belongs to Q's 432 additions. Each project is fixed before the first question. The next question can depend on earlier replies.

| Method | Observations | Exceptions exposed out of 432 |
|---|---:|---:|
| Row by row | 10 | 204 |
| Best fixed set | 10 | 234 |
| Best fixed set | 14 | 428 |
| Best fixed set | 15 | 432 |
| Adaptive tree | At most 10 | **432** |

The tree never rejected P on its 2,536 tables. A separate adversarial search ruled out a nine-question guarantee. Each exception has a witness of six or seven entries if we already know where to look. The gap between seven and ten is the price in worst-case observations of locating a witness without seeing the table first.

A project in P is also possible under Q. No amount of inspecting that project alone could establish which policy governed it. These numbers concern detecting exceptions. The tree was not optimized for predicting the hidden entry.

## What an exception teaches

We reduced the 432 additions to two three-by-three patterns. One has exactly one A in every row and column, the other exactly one S. We asked when either pattern was justified even if Q was wrong.

| Evidence on the 432 exceptional projects | Projects establishing a particular new pattern |
|---|---:|
| At the moment the tree stopped | 0 |
| After questions guided by Q | 324 |
| With all fifteen available decisions | 324 |

The other 108 projects remain unresolved. For example, `m112c` and `m112d` differ only at the hidden entry. The first contains a new pattern. The second contains neither. Both refute P. Assuming Q would silently dismiss the second possibility.

## A failure that changed the method

We also examined **all 62,568 tables outside Q**. The initial tree ruled out P on 27,984 of them. On the rest it stopped while a P explanation still fit the observed entries. We kept that initial tree fixed and studied the 27,984 detected cases.

The original follow-up searched only for patterns predicted by a surviving Q table. Once no complete Q table fit, it stopped. That missed **2,916** cases where a pattern could still be learned.

For example, on project `m0a7c` the first follow-up answer eliminated Q. A second procedure kept looking for a pattern wherever the observed values in that part of the table still fit. Three more decisions revealed this arrangement.

| Reviewer | Topic 1 | Topic 2 | Topic 3 |
|---|---|---|---|
| 0 | S | A | A |
| 1 | A | A | S |
| 2 | A | S | A |

The observations establish a reusable relationship even though the explanation that suggested looking for it has failed. The learner can now license repetitions and reorderings of this pattern under the supplied structural assumption.

| Follow-up on the 27,984 detected cases beyond Q | Cases establishing a pattern | Additional observations across all cases |
|---|---:|---:|
| Require a surviving Q explanation | 3,124 | 45,298 |
| Test placements directly | **6,040** | 109,332 |
| Row order with the same early stopping rule | 6,040 | 136,602 |

Testing placements recovered every pattern-bearing case identifiable with fifteen entries in this group. Every retained pattern was checked against all completions of the observed evidence. On the original 432 cases, direct testing required 142 more replies in total than using Q, with the same 324 successes.

## Limits and next question

All decisions were synthetic and error-free. We chose the diagnostic submissions, the structural assumption and the criterion for constructing a rival. The learner cannot certify a general prohibition from a finite positive history. On tables beyond Q, forcing the tree's conditional target predictions produced **14,208 wrong answers**. The repair concerns learning patterns after detecting an exception. It leaves the initial tree's blind spots and the problem of target prediction open.

The next question is whether the learner can recognize **when to keep investigating even though its current explanation still fits**. The 34,584 overlooked cases give us a concrete test.

**Follow-up.** [Continuing an inquiry](../continued_inquiry/README.md#correcting-the-earlier-count) separates these 34,584 cases into 32,592 detectable conflicts and 1,992 that cannot be distinguished from a P table while 00 stays hidden.

[Evidence, arguments and replay](EVIDENCE.md) · [Original plan](PLAN.md) · [Revision plan](REVISION_PLAN.md) · [Local comparison](LOCAL_PLAN.md). Same-author checks. Provisional, with L1 open.
