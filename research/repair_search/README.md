# What can a learner conclude after its explanation fails?

**13 December 2026 · exploratory L1 study.** A program constructed rival explanations after four projects contradicted its original rule. In the most informative example, **the same source, the same reports and the same follow-up evidence support opposite answers**. Only the assignment of one reviewer changes. A preference for small explanations hid one of the answers.

The practical lesson is to use simple explanations to guide the search, then check what else each retained explanation permits before making a prediction.

## The decision

Each synthetic project is a table of review rules. A requires distinct authors. S requires distinct sources. Two authors citing the same source pass A and fail S. A project can select, reorder or repeat whole rows and columns from a source table. Each string below gives one reviewer's decisions across topics.

| Project | Reviewer 0 | Reviewer 1 | Reviewer 2 | Reviewer 3 |
|---|---|---|---|---|
| B | SAS | ASS | SSS | |
| C | SSA | SAS | ASS | |
| D | AAA | ASA | AAS | |
| Target Y | `?AAA` | ASAA | SASS | ASSS |

In the [previous study](../source_inquiry/README.md), one common source from a catalog of 160 predicted S from B and the visible target. C and D together ruled out that explanation. The supplied alternative allowed two sources and required A. Here we removed that ceiling and let the program split groups of projects and question entries in the copies of C and D. We also tested whether the catalog itself was too narrow. The hidden entry was never read.

## One table, two answers

The program constructed this source after we allowed it to add reviewer and topic profiles. Its first four rows also form a possible new project.

| Source row | Topic 0 | Topic 1 | Topic 2 | Topic 3 |
|---|---|---|---|---|
| 0 | A | A | **A** | A |
| 1 | A | A | A | S |
| 2 | A | A | S | S |
| 3 | A | S | **S** | A |
| 4 | S | S | A | S |
| 5 | S | S | S | A |

Read topics **2, 3, 0, 0** in order. Row 3 gives `SAAA`. Row 0 gives `AAAA`. Both match the visible first row of Y. Rows 1, 5 and 4 supply the other three reviewers in either case. Even the uncertain report that generated the original catalog fits as a sample from this table. [Verify every selection](EVIDENCE.md#one-table-two-answers).

Suppose we now observe the first four rows as a new project, with no information linking its reviewers to Y. For each answer, first keep only those sources that cannot be made smaller on either axis without enlarging the other. Under that rule the learner says S. It had already found the table above while looking for S. It overlooked the A assignment because it had found smaller ways to produce A.

We checked **all 65,536** possible four-by-four follow-up projects. Both calculations below retain the same sources and the original compatible pairs. The difference is whether a retained source can justify an answer for which it was larger than necessary.

| How answers are assigned | S only | A only | Either | Neither |
|---|---:|---:|---:|---:|
| Keep each table only for the answer that made it minimal | 27,336 | 0 | 35,656 | 2,544 |
| Allow every answer each retained table can produce | **0** | **0** | **62,992** | **2,544** |

Every apparent decision disappeared. This comparison concerns one additional project with no verified links to Y. A project in the last column conflicts with both explanations. [Counts and interpretation](EVIDENCE.md#what-another-project-can-establish).

## What changes when we know a relationship?

In the displayed example, D's first reviewer uses source row 0 and its second uses row 3. Establishing which of these rows Y uses would settle the answer between those two assignments. Across all the retained alternatives, **none of the 18 individual row or column comparisons** settled it on either reply.

Two verified matches together can do more. Suppose Y's first reviewer is both B's third reviewer (SSS) and D's first reviewer (AAA). That row must have at least six different topics. A single source needs at least four rows to explain Y. The exact minimum is **24 cells for S and 28 for A**. With four rows and six topics, S is forced. Adding one topic allows A. [Short proof and both tables](EVIDENCE.md#when-two-matches-suffice).

With no size bound, whenever the matches leave the missing cell genuinely unobserved, we can construct both answers. This holds for all 343 such match patterns in the specified inquiry. Relationships tell us which decisions can be combined. The limit on the size of the source still matters.

## What if a report was copied incorrectly?

The original catalog remains useful for a narrower question. Can it explain a discrepancy through copying errors alone? We supplied two operations for revising assumptions. The learner generated [176 minimal repairs](repairs.csv) from the conflicts.

| What the repair changes | Count |
|---|---:|
| Only copied entries | 81 |
| Only which projects share a source | 3 |
| Both | 92 |

With accurate copies, two minimal groupings require A and one requires S. With copying errors, checking the minimum number of changes can be misleading too. Correcting two entries can restore a fit even when a third entry really was miscopied.

The program chose entries to verify by rebuilding the alternatives after each reply. It took **13.58 checks on average**, compared with 14.68 in row order, over every possible pair of original C and D tables weighted equally. Both methods sometimes needed all 18. The task was to decide whether one catalog source was sufficient. Establishing that every copy was accurate takes all 18 checks. [Strategy comparison and limits](EVIDENCE.md#choosing-a-check).

## Research consequence

A learner needs to keep track of which conclusions depend on a choice it made during search. The next question is whether it can detect that dependence on a fresh problem and choose a useful relationship to investigate **before** committing to an answer.

The operations, table language and types of questions were supplied. This is a synthetic demonstration of one aspect of [Structural Counterfactual Capacity](../../specifications/STRUCTURAL_COUNTERFACTUALS.md). It does not establish physical provenance, general intelligence or independent qualification. L1 remains open.

[Original plan](PLAN.md) · [Methods, counterexamples and replay](EVIDENCE.md) · [Active tracker](https://github.com/etblink/relational-intelligence/issues/28)
