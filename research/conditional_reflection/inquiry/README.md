# RI-CR-03 — When is sufficient evidence worth acquiring?

2026-12-21 Pacific. **L1 exploratory, exact finite calculation, not qualified.** [Frozen plan](PLAN.md), [source](inquiry.py), [complete outputs](results.json), [same-author reference checker](check.py). Extends [RI-CR-02](../monitoring/README.md). Related to [prior cost-aware inquiry](../../cost_inquiry/README.md) (weighted expected payoff and hard burden cap), [diagnostic stopping](../../quantum_information/RI_DIAGNOSTIC_STOP_RESULTS.md) (specified prior), [bounded-regret selection](../../quantum_information/RI_ROBUST_REGRET_RESULTS.md) (prior ambiguity hull), [reviewer burden](../../provenance/reviewer_burden/README.md) and [targeted repair](../../targeted_repair/README.md) (SCC3A pair coverage). No additional donor math or Lean machinery.

## Contract

The six-draw laws, moments, four cell sums d and six extra sign-weight queries are precisely those in RI-CR-02. There are 54,264 laws and 572 historical zero-cell-sum signatures. The current low-order moment report matches its historical value with true raw sums allowed error at most 2 in each coordinate. Collapse compatible laws to distinct d vectors. The resulting 12 state sets (maximum size 35) are sufficient for the target and all future probes in this study. Full law recovery never enters the optimization. The actual worst bounded-Gram cancellation error is sum |d|/6. Compare exact zero and at most 1/3.

Each query has four artificial acquisition modes (mode index, error radius, self cost, external calls):

| Mode | Radius | Self cost | External calls |
|---|---:|---:|---:|
| 0 local coarse | 2 | 1 | 0 |
| 1 local fine | 1 | 2 | 0 |
| 2 local exact | 0 | 4 | 0 |
| 3 external exact | 0 | 1 | 1 |

Raw integer reports may be any value within the error bound. Reports are adversarially variable with a stable hidden state. We assume every mode is available subject to the stated cap, no changing access or discounts, positive own costs, and no extra costs for the historical recheck or calculating the decision. External calls are a separately counted, hypothetical burden; they are neither actual requests nor interchangeable with self-cost units. Only deterministic policies considered. No prior is assigned to laws or report errors. Bound external calls on every path by b=0,1,2.

## Optimal classification

For fixed schedules, an opposite-label pair is distinguishable if and only if at least one scheduled report has disjoint integer intervals for the pair (centers differ by more than twice the radius). Otherwise a common complete report vector exists, so no deterministic decision can be correct on both. Repeated uses of a given weight can be reduced to its most precise mode: if any separates a pair, that mode does. Removing repetitions cannot increase cost or external burden. Enumerate every single-mode-per-weight schedule up to cost 8, enough by the prior two-exact-query bound.

For current possible state set S, let S(a,r) retain states compatible with report r of action a, cost c(a), burden k(a). For unanimous labels C(S,b)=0. Otherwise the optimal worst-case self cost is

    C(S,b) = min_a [c(a) + max_{r: S(a,r) nonempty} C(S(a,r), b-k(a))],

where affordable actions have k(a)<=b. For the implemented recurrence restrict to actions for which every possible report strictly shrinks S. If an action has an unchanged-state branch, any optimal policy following that branch has the same information as before and no greater future access than before. Starting directly with that continuation is admissible and costs strictly less in the worst case than taking the action. Thus such an initial action cannot be necessary for an optimum. Induct on set cardinality for the remaining finite recursion. The reference implementation instead allows unchanged branches and inducts on positive remaining self budget.

## Outcomes

Counts at zero cost: 96 (target exact zero), 192 (target error <=1/3). Every other case of the respective target has the same guaranteed classification cost at each cap. All mixed cases require two exact local checks if only exact access is available. In the table, the optimal adaptive and best fixed costs coincide for all state sets and caps.

| Target | Mixed cases | External cap | Best adaptive | Best fixed | Exact-only fixed |
|---|---:|---:|---:|---:|---:|
| Exact zero | 476 | 0 | 8 | 8 | 8 |
| Exact zero | 476 | 1 | 5 | 5 | 5 |
| Exact zero | 476 | 2 | 2 | 2 | 2 |
| Error <=1/3 | 380 | 0 | 4 | 4 | 8 |
| Error <=1/3 | 380 | 1 | 3 | 3 | 5 |
| Error <=1/3 | 380 | 2 | 2 | 2 | 2 |

With no external availability, the tolerated-error mixed cases use two radius-one checks instead of two exact checks. With cap one they use one local fine and one external exact check. Cap two permits two external exact checks for both targets. Exact-target mixed cases use only exact checks at all three caps. No adaptive worst-case own-cost improvement on any of the 572 signatures at either tolerance and any cap; this does not rule out improvements in expected cost or individual report paths. Coarse checks give no additional fixed-schedule cost reduction in these results. The four acquisition prices deliberately create a tradeoff, not an observation of an external party's cost or benefit.

## When to stop: absolute cost versus regret

Suppose the low-cost terminal action (cost zero) is permitted only when all live states satisfy the chosen target; the exact fallback is always correct and costs F>0 to the inquirer, with no external calls. Query costs are sunk after acquisition. Use a mixed initial set S with both labels. If all states are safe, take zero-cost action. If all unsafe, take exact fallback immediately.

**Absolute worst-case self cost:** in any safe policy, some unsafe world must incur at least F; the immediate fallback achieves F in every world. Hence no positive-cost inquiry can strictly improve the minimum absolute worst-case cost. This is a consequence of the objective, not a universal injunction against inquiry.

**Worst-case regret against an oracle:** the oracle knows whether the cheap action is valid, pays zero if safe and F otherwise, and pays no inquiry costs. Regret is total self-cost minus that oracle cost for the same world. Immediate fallback has worst-case regret F. Full classification followed by the oracle action has worst-case regret C(S,b), the minimum guarantee cost from above. Conversely, any hard-safe policy which fails to settle a mixed terminal set must use fallback there, and some safe world reaching that leaf pays F plus acquisition cost. A policy which uses fallback even at safe-only leaves also incurs at least F in those worlds. Any policy with regret strictly below F therefore must settle the decision on every possible path and choose the matching terminal action, which requires worst-case regret at least C(S,b). Together the optimal value is exactly min(F,C(S,b)); ties can choose immediate fallback. This proof charges inquiry cost on actual paths and makes no prior assumption. The policy family and regret comparator matter; no general claim about learned regret, all utility functions, or risk tolerance.

Strict reductions in worst-case regret compared with immediate fallback, by fallback cost. Already-safe cases are excluded (no inquiry needed), but denominator remains 572 historical signatures per target.

| Target | External cap | F=2 | F=4 | F=6 | F=8 | F=10 |
|---|---:|---:|---:|---:|---:|---:|
| Exact zero | 0 | 0 | 0 | 0 | 0 | 476 |
| Exact zero | 1 | 0 | 0 | 476 | 476 | 476 |
| Exact zero | 2 | 0 | 476 | 476 | 476 | 476 |
| Error <=1/3 | 0 | 0 | 0 | 380 | 380 | 380 |
| Error <=1/3 | 1 | 0 | 380 | 380 | 380 | 380 |
| Error <=1/3 | 2 | 0 | 380 | 380 | 380 | 380 |

Illustration: for F=6, exact-zero inquiry is not worthwhile on worst-case regret under cap zero (8>6), but becomes worthwhile under cap one (5<6). At the tolerated target, local inquiry is already worthwhile (4<6). This is a way to avoid demanding someone else's time simply to acquire unnecessary precision, if the tolerated target is independently justified. Do not relax a target because it makes inquiry convenient.

**Expected-cost negative control:** three equally likely worlds, two safe and one unsafe; one query costing 1 distinguishes the first safe world from the other two. F=6. Query and use fallback on the mixed reply has expected own cost (1+7+7)/3=5, less than immediate fallback 6. Worst-case absolute cost and regret are both 7, worse than 6. Incomplete inquiry can be valuable under a stipulated prior even when full classification is not available. This illustrates the boundary of the regret result.

## Verification and custody

Reference enumerates count histograms using the prior same-author checker, actual absolute comparisons for compatible low moments, explicit integer-report sets, and budget feasibility including unchanged branches. It verifies each stored signature and live state set, and every optimal cost including the exact-only fixed baseline by direct report intersections. Successful checks: 54,264 laws; 572 signatures; 12 sets; 24 labeled targets; 72 cap/target combinations; 216 optimum costs; 30 gain counts; expected-cost control. No independent scientific review. Source, results and reference all standard-library Python; no random seed or empirical timing claim.

From this directory:

~~~sh
python3 -B inquiry.py > /tmp/ri-cr03.json
cmp /tmp/ri-cr03.json results.json
python3 -B check.py
~~~

## Decision and boundaries

Retain the fixed two-query baseline. The additional policy complexity brought no worst-case gain here. The result is a model-independent decision contract: target correctness, observation precision, resources, and impact on others are different inputs; stop when already sufficient, and use an independently defensible criterion to decide what to spend on further certainty. This can inform the Agape-inspired practice of considering others' burdens, but no intrinsic value, consent, obligation, payoff from altruism, or HoE physics follows from stipulated arithmetic. A burden cap is neither a measurement of harm nor an authorization to spend that burden. The ability to classify compresses the state relative to both the chosen action and available observations; it cannot infer unmodeled states, access changes or costs.

Next minimal question: **Can an intelligence detect that the assumptions used to price an inquiry have changed before committing someone else's resources?** Seek a concrete observed counterexample that alters the decision, reuse existing calibration and provenance results, and avoid further infrastructure or artificial optimization if no discriminating probe exists. No changes to source mathematics, architecture, execution gates, or qualified results.
