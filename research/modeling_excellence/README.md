# RI-ME-01 · When does doing what the expert does cost more?

21 December 2026 · Exploratory L1 · [Prospective plan](https://github.com/etblink/relational-intelligence/commit/c4979afa8f74a6cb10929542621896f0a5df0abd) · [First calculation](https://github.com/etblink/relational-intelligence/commit/cfceaaf7cc6db9a138df02388e082b588e4c5253) · [Gate](https://github.com/etblink/relational-intelligence/issues/28)

**Keep a record of what the reviewer could have checked, what they checked first and what was already known.** In this synthetic task the final verdict reveals nothing about the order. One additional demonstration made the learner match the teacher more closely without saving any work. A change in the relationship between checks made it worthwhile to depart from the teacher's routine.

[RI-ME-02](priorities/README.md) follows this question through partial overlap, missing source records and choices that separate reviewer delay from contributor burden.

[RI-ME-03](imperfect_teacher/README.md) asks when an imperfect teacher can be corrected and how a common error can make the learner reject a better choice.

[RI-ME-04](self_correction/README.md) tests when the learner can retract its own interpretation before challenging a new choice, including a fault shared across reporting batches.

[RI-ME-05](hidden_incidence/README.md) asks which shared recording failures a learner can discover from anonymous measurements and when hidden alternatives change the teacher it can identify.

[RI-ME-06](intervention/README.md) compares minimal upstream interventions under Gaussian calibration and uses game-theoretic counterfactuals to challenge inference about the reasons for cooperation.

## One review, two situations

A reviewer checks three records. Acceptance requires all three. Stop at the first failure. Check A costs one unit and fails half the time. B costs two and fails half the time. C costs two and fails a quarter of the time. The teacher starts with A, then B, then C, ranking by unconditional failure probability per unit of cost.

| Relationship, with individual risks and costs fixed | A then B then C | A then C then B |
|---|---:|---:|
| Independent checks | **2.50** | 2.75 |
| A and B always agree, C is independent | 3.00 | **2.75** |

Entries are expected work. After A passes, B can still reject half the items in the first situation. In the second it cannot reject any. C can still change the answer. B is still required if C passes. The change preserves the decision on every outcome.

The same first move therefore admits two explanations. The reviewer might follow a fixed list of marginal risks or continually ask which check can still change the decision at least cost. In independent cases these explanations predict the same order. An example with a shared source separates them. We supplied the source relationship and the alternative procedure. No learner discovered that dependency or inferred a person's motives.

### How much does knowing the relationship matter?

Across 343 settings with duplicate outcomes, delaying the second copy improved on the teacher 243 times, tied 100 times and lost zero times. The corrected order attained the minimum in all 343. Applied blindly to the independent controls, the same change increased work 227 times and tied 116 times. Mean savings were 25/98 units on duplicates and −4175/10976 on independent checks. These means weight the constructed settings equally.

For independent checks i and j, compare cᵢ + (1 − pᵢ)cⱼ with cⱼ + (1 − pⱼ)cᵢ. Both orders reach the remaining checks with the same probability. The smaller expected cost puts larger p/c first. For exact duplicates A and B with A cheaper, placing A before B cannot increase work. Once A passes, B adds no chance of early rejection. Move B last. The remaining A versus C decision is the independent comparison above. This argument assumes mandatory records, additive costs and precisely the stated dependencies.

A further implication for the example in the table is that if the duplicate situation has prior probability s, the fixed order costs 2.50 + 0.50s and the alternative costs 2.75. Their preference reverses at s = 1/2. At that prior, perfect advance knowledge costs at most 0.125 units to be worthwhile, with equality giving indifference. This follows by averaging the two row minima, giving 2.625. It is a calculation about this example, not a measured price.

## What the learner recovered from behavior

A check is a pair (q,c) with failure probability q/8 and cost c. The supplied candidate family ranks by q divided by c raised to k/d. The code compares qᵈ/cᵏ exactly. The teacher uses k/d = 1. Ties favor lower cost. The learner keeps every rule agreeing with the demonstrated first choices. It never receives the teacher's parameter. The learner knows the family, including the relevant features, in advance.

| Evidence available | Compatible rules, d = 8 | Compatible rules, d = 80 | New triples with unanimous first choice | Unanimous complete order |
|---|---:|---:|---:|---:|
| All pair verdicts in menu A | 25 | 241 | 382/560 | 323/560 |
| First choices at equal cost | 25 | 241 | 382/560 | 323/560 |
| First choices on all 36 pairs in A | 3 | 29 | 532/560 | 520/560 |
| One additional comparison in B | 2 | 13 | 560/560 | 560/560 |

The last two columns were identical on both grids. The learner chose the question that minimized the larger remaining group, without reading test cases. Should the reviewer first inspect a check with risk 2/8 and cost 1, or one with risk 6/8 and cost 3? The teacher chose the cheaper one. The risk per unit is identical. On the finer grid the answer retained k = 80 through 92. No other menu B pair split that group.

**The 40 newly settled orders were all ties in expected work.** Every rule surviving menu A was already optimal on all 560 triples. For example, on (1,3), (3,3), (5,5), the last two checks have equal failure probability per cost. Knowing which comes first improves fidelity without improving the outcome. Even a flawless transcript can preserve an incidental habit.

| Procedure | Minimum expected work attained | Mean excess work | Largest excess |
|---|---:|---:|---:|
| Cheapest first | 273/560 | 12767/17920 | 469/64 |
| Incomplete account, likeliest failure first | 494/560 | 803/8960 | 7/4 |
| Complete account, failure probability per cost | 560/560 | 0 | 0 |
| Teacher and every final fitted rule | 560/560 | 0 | 0 |

The complete explanation sufficed immediately. The incomplete explanation was deliberately constructed. Observation cannot be credited with a general advantage over instruction, and the demonstration count is not a comparison of teaching cost.

## Where imitation fails to identify a priority

- **Mistaken demonstration.** Reversing one first choice at a time on menu A produced 34 contradictions on each grid. On the coarse grid one change silently substituted k = 6 and one left three false candidates. Both changes left multiple false candidates on the fine grid. A consistent fit can preserve an error.
- **Wider menu.** In a [follow-up prompted by the initial agreement](FOLLOWUP.md), all 1,176 pairs with q and c from 1 through 7 exposed five disagreements on the coarse grid and seven on the fine grid. Every disagreement costs something. For (2,2) versus (7,6), the fine-grid extremes choose different checks. Starting with the cheaper one costs 6.50 on average versus 6.25 for the other. This overlapping menu is a boundary check, not another held-out sample.
- **Uncertain tie convention.** Allowing either preference on equal scores left 3 or 25 parameter/convention pairs respectively. Complete orders on the original 560 remained unanimous.

This applies the [finite witness criterion](../quantum_information/RI_WITNESS_SUFFICIENCY.md) to rankings. The hypotheses are candidate rules. The observation is the vector of first choices. The targets are an order, its expected cost or a parameter. A target is identifiable for the observed record exactly when all compatible rules agree on it. That condition can hold for cost while failing for order and for the underlying parameter. No linearity is assumed and no Lean qualification transfers.

## Interpretation and next question

The [original discussion](https://github.com/etblink/relational-intelligence/blob/df35b67d09bc5b86846efcae17bbe109ded0f029/research/provenance/continuity_audit/MODELING_EXCELLENCE.md) concerned modeling behavior and adopting an expert's attitude. Here the observable counterpart of an attitude is which priority survives a change in circumstances. We supplied the value of accurate, economical checking. We only fitted a ranking rule. Even perfect prediction cannot identify whether the reviewer cared about truth, followed instructions or had another reason to act identically.

This extends [inquiry from past decisions](../decision_inquiry/README.md) and the [matched control for selective restraint](../provenance/selective_restraint/README.md). The shared-source case was motivated by [RI-WD-06](../provenance/shared_origin/README.md). Actual reports sharing code need not have identical outcomes.

**Next question.** When the expert changes course, can the learner discover which reports share a source from the available provenance, without receiving a duplicate flag? Hold report wording, individual risk and cost fixed. Include partial overlap and an unrelated edit. Allow the learner to ask for evidence when the lineage is insufficient. Score accuracy and work separately from resemblance to the demonstrator.

## Evidence and reproduction

- [Plan and exact menus](PLAN.md) · [First implementation](study.py) · [Machine-readable results](results.json) · [Boundary code](boundary.py) · [Boundary results](boundary.json) · [Second calculation](check.py)
- Run in this directory with Python 3.12.16 and assertions enabled. The second calculation compares integers by cross multiplication and enumerates outcome probabilities and stopping costs for all six orders. It imports no candidate code. Same author and premises throughout. No independent review, model call, human trial, training, LAB-0 or qualification.
- In the JSON, order indices begin at zero. The suffix 64 denotes units of 1/64 and the suffix 8 denotes units of 1/8. The two grids are reported separately.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 boundary.py > "$out/boundary.json"
cmp boundary.json "$out/boundary.json"
python3 check.py
~~~

## Research context

[Sullivan et al. (2014)](https://pubmed.ncbi.nlm.nih.gov/24667500/) documented omissions in three experts' procedural teaching and found that prompting elicited additional detail. [Collins, Brown and Holum (1991)](https://www.aft.org/ae/winter1991/collins_brown_holum) discuss demonstration together with guided practice and articulation. [Cao, Cohen and Szpruch (2021)](https://arxiv.org/abs/2106.03498) study why observed policies need not uniquely identify rewards in a different mathematical setting. [Sequential inspection of series systems](https://archive.dimacs.rutgers.edu/People/Staff/froberts/DetectionOptimization1-27-07.pdf#page=12) provides background for the standard ordering comparison. These sources motivate the design. The calculations here do not evaluate neuro-linguistic programming.
