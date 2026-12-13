# What should a learner remember across projects?

**13 December 2026 · exploratory L1 study.** In one worked example, three earlier projects each left a new decision unresolved. **Any two together determined the answer.** The learner could tolerate a whole report being wrong without knowing which one. Even after it settled the decision, fifteen possible source tables remained.

The key assumption was that the projects drew on one common source beyond the old archive. We tested what happens when that assumption fails.

## A forecast from three inconclusive reports

Each row describes a reviewer. Each column describes a topic. A means the review requires distinct authors and S means it requires distinct sources. Two authors citing one source would pass A and fail S.

A new project can select, repeat or reorder whole rows and columns from one earlier table. We assume the available tables are the [archive](../decision_inquiry/archive.csv) and one uncertain four-by-four source. We use the [previous worked example](../report_checks/README.md) with one hidden entry, one possible copying error and one possibly reversed reviewer convention. There are 160 possible source tables. Each project can use different rows and columns. No reviewer names link the projects.

Here are three small projects. Each three-letter string gives one reviewer's decisions across three topics.

| Project | First reviewer | Second reviewer | Third reviewer |
|---|---|---|---|
| B | AAA | AAS | ASA |
| C | AAA | AAS | ASS |
| D | AAA | ASS | SAS |

On a fourth project, can we predict the missing decision?

| Reviewer | Topic 0 | Topic 1 | Topic 2 | Topic 3 |
|---|---|---|---|---|
| 0 | **?** | A | A | S |
| 1 | A | A | S | S |
| 2 | S | S | S | S |
| 3 | S | S | S | S |

We asked which possible source tables could account for the evidence together. The same source may permit both answers. Counts are possibilities, with no probabilities attached.

| Earlier projects treated as accurate | Sources allowing S | Sources allowing A |
|---|---:|---:|
| None | 52 | 114 |
| B | 3 | 12 |
| C | 18 | 45 |
| D | 3 | 19 |
| B and C | 0 | 9 |
| B and D | 0 | 6 |
| C and D | 0 | 12 |
| All three | 0 | 6 |
| Any two or more, without knowing which | **0** | **15** |

The answer is **A**. If one report is wrong, at least one of the three pairs is accurate. Every pair rules out S. The final row counts distinct sources across the pairs. [Reproduce the example](examples.csv).

## Why the answer survives

An S completion would require the source to contain both a reviewer who always answers S and a reviewer who always answers A to account for two of the small projects. The recorded source already has three fully observed reviewers with two As and two Ss each. A reversal preserves that balance. One copied bit cannot turn any of them into a constant reviewer. Only the incomplete row could be constant. [Proof and counterexample](EVIDENCE.md#why-the-answer-is-a).

The [preceding study](../report_checks/README.md) found 384 panels where some pair of reviewers must exhibit all four joint answers, even though the participants are uncertain. We repeated this forecast on all 384 with the same three small projects, allowing one of them to be wrong.

| Allowed copying errors in the original source | Panels still guaranteeing a pair | Panels forcing A | Panels allowing both answers |
|---|---:|---:|---:|
| At most one entry | 384 | 384 | 0 |
| Up to two entries on one reviewer | 384 | 288 | 96 |
| Up to two entries on different reviewers | 0 | 384 | 0 |

This distinguishes two kinds of knowledge. A positive pattern tells the learner what can occur. A prediction may depend on knowing what cannot occur. Their dependence on the evidence differs. The [two concrete source tables](EVIDENCE.md#two-errors-in-different-places) show both effects.

## How often did the memory help?

The initial experiment used **one** accurate three-by-three project and a new project with one hidden answer. It covered 12,909,640 distinct observable inputs consistent with the common-source assumption.

| What the learner remembers | Definite answers | Share of visible inputs |
|---|---:|---:|
| Which projects are possible individually | 5,322,312 | 41.23% |
| Which sources can explain the projects together | 6,156,432 | 47.69% |

Both methods abstained when both answers fit. Linking the alternatives yielded **834,120 additional correct answers**. In 642,492 of those cases, neither later project was historical and neither could be generated from the other. Disclosing the true copying and convention settings preserved every justified answer and resolved about 40% of the previously ambiguous cases when counted by compatible project pair and setting. [Comparisons and denominators](EVIDENCE.md#what-linking-changed).

The assumption matters. Allow a different source for each project and **every additional answer has an indistinguishable opposite case**. With at most two source tables, the three-report example becomes ambiguous on all 384 panels. Other histories can still teach the learner something if they already require both sources. A third available source eliminates all gains from these small histories. [How many sources are enough?](EVIDENCE.md#allowing-more-sources)

## Design consequence

Keep the evidence for each conclusion, including the alternatives that each observation excludes. When a correction narrows the alternatives, retain any still-supported answer. When a correction replaces a premise, recompute dependent conclusions. We found a [single-bit replacement](EVIDENCE.md#when-a-correction-reverses-a-decision) that reverses an answer.

A next test is whether the learner can choose a small investigation that distinguishes competing assumptions about shared sources, or recognize when the available observations cannot distinguish them. These calculations supply the possible transformations and source limits. They establish neither real-world prevalence nor independent scientific qualification.

[Evidence and replay](EVIDENCE.md) · [Initial plan](PLAN.md) · [Separate sources](FOLLOWUP.md) · [Combined evidence](MEMORY.md) · [Two parents](TWO_PARENTS.md) · [Structural explanation](EXPLANATION.md) · [Error location](LOCATION.md). L1 remains open.
