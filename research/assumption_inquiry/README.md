# When two assumptions hide the same mistake

**13 December 2026 · exploratory L1 study.** A program checked the assumptions behind its own provisional decision. Sometimes it could question either assumption in isolation and still reach the same wrong answer. **Only questioning both together exposed a counterexample.** The program then selected which relationships to verify before it committed.

The [previous study](../repair_search/README.md) showed how a preference for small explanations can hide an answer. Here we tested whether a program could locate the responsible preferences on a fresh task. We supplied the rule, preference types, reconsideration procedure and available kinds of questions. The program had to find the counterexamples and select the comparisons.

## An approval that survives two separate challenges

Five reports discuss a claim. Report 5 has been withdrawn. We can still compare its metadata with the others. The claim retains support if **some three of reports 1 through 4 have different authors and cite different primary sources**. The same three reports must satisfy both conditions.

Suppose we have the following reliable evidence. Each pair lists two reports known to differ.

| Relation | Pairs known to differ |
|---|---|
| Author | 12, 13, 14, 15, 23, 25, 45 |
| Source | 13, 14, 25, 34, 35, 45 |

The program tries to explain the observations with as few authors and as few sources as possible. Three of each suffice. It provisionally approves the claim.

- **If the three-author limit stays**, reports 1, 2, 3 have different authors. Report 5 differs from 1 and 2, so it must share 3's author. Since 4 differs from 5, reports 3 and 4 have different authors.
- **If the three-source limit stays**, reports 3, 4, 5 use different sources. Report 1 differs from 3 and 4, so it must share 5's source. Since 2 differs from 5, reports 1 and 2 use different sources.

Either limit blocks the only way support can fail in this record. When both are questioned, the program finds this assignment.

| Report | Author | Source |
|---|---|---|
| 1 | Ada | X |
| 2 | Ben | X |
| 3 | Cy | Y |
| 4 | Cy | Z |
| 5, withdrawn | Dee | W |

Every recorded difference still holds. Any selection of three active reports includes both 1 and 2 or both 3 and 4. The first pair shares a source. The second shares an author. **No triple qualifies.**

The program chose these two questions.

1. Do reports 1 and 2 cite the same source?
2. Do reports 3 and 4 have the same author?

Two yes replies overturn the approval. Either no confirms it. [See why those are the decisive comparisons](EVIDENCE.md#the-smallest-false-approval).

The example came from a search across 3,591,025 logically different five-report records. Thirteen comparisons are the minimum for a false approval hidden from both individual checks. The 48 minimum records are relabelings of one structure, including exchange of the two relations. The same program selected sufficient comparisons in all 48. If either decisive comparison was unavailable, even all remaining replies could leave the mistake undetectable.

## What changed on the original test

We first tested 9,600 different visible records, covering 64,896 combinations of an underlying assignment and an observation layout. The initial layouts only produced wrong rejections. That prompted the separate search for false approvals above.

| How the program treated its preferences | Right | Wrong | Open |
|---|---:|---:|---:|
| Trusted both preferences | 50,178 | 11,520 | 3,198 |
| Challenged each separately | 42,354 | 2,880 | 19,662 |
| Also challenged them together | 36,414 | 0 | 28,482 |
| Then chose up to two questions | **58,768** | **0** | **6,128** |
| Used the entire available menu | 58,944 | 0 | 5,952 |

Questioning the preferences temporarily withheld 13,764 correct decisions. Follow-up questions recovered 10,948 of those, corrected 8,880 errors and settled 2,526 cases with no initial prediction. A fixed pair of questions chosen from the initial evidence settled just 28 fewer cases than the adaptive strategy. [Comparison and costs](EVIDENCE.md#what-the-questions-bought).

When both limits were supplied as verified facts, the same initial selection was justified in the worlds meeting those limits. The program needed to remember **why** an alternative had been discarded. Starting from all feasible explanations gave the same warranted answers as the full audit. The audit additionally identified the assumptions responsible for a vulnerable prediction.

## Knowing what to ask

Every case that could be settled at all had a proof requiring at most two extra comparisons. Yet four initial records required up to **four** questions to find the right proof or establish uncertainty. A short proof can be hard to locate before seeing the replies. [Four-question example](EVIDENCE.md#why-four-checks-can-be-necessary).

A [second procedure](direct.py) worked directly with known matches and differences. It found which questions guaranteed a decision without enumerating hidden assignments or giving them probabilities. In 48 of the 248 initially certain approvals, the program knew that a qualifying triple existed while every particular triple could still fail. [Worked example](EVIDENCE.md#support-without-a-named-triple).

## Implication for the next experiment

Keep the evidence for a decision separate from the preferences used to find it. Record which assumptions exclude a contrary explanation. Test combinations when single changes leave the decision intact.

The next question is whether the program can **learn which assumptions to reconsider** when the number of choices grows, while preserving the ability to detect rare joint failures. Here we supplied the audit procedure and could exhaust the small comparison space. These are finite, synthetic findings with same-author checks. They establish no general capacity for independent self-criticism.

[Methods, proofs and replay](EVIDENCE.md) · [Initial plan](PLAN.md) · [Active tracker](https://github.com/etblink/relational-intelligence/issues/28)
