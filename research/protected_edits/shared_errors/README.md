# RWSP-03 | When does common origin change the choice of observations?

18 December 2026 Pacific · Provisional L1 mathematics · [Frozen plan](PLAN.md) · [Decisions](decisions.csv) · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28)

**Matching readings do not establish a shared source under the stated assumptions.** Even so, 746 of 1,800 calibration records admit a single purchase and readout that meet both limits at every compatible source arrangement's minimum price. Another 912 establish impossibility across the menu. Only 142 require a trusted source comparison to settle the minimum-price decision.

## One case where the answer matters

Use the normalized directions from the [RWSP-01 witness example](../witness.json). P reads X + Y. A reads X at price 1. B reads Y at price 4. We want a linear change of zero on X and one on Y. Allow worst absolute output error 1/100 and squared coefficient norm 2. P and A each have error radius 1/20. B has radius 1/100.

Suppose P and A have identical normalized calibration residuals, and B has the opposite sign. Two origins fit the data.

- P and A share a single error and B is separate. Subtracting A from P cancels that error exactly, so price 1 suffices.
- All three sources are separate and two happened to agree. On the next reading, opposite extreme errors in P and A give a difference error of 1/10, ten times the tolerance. B alone meets the tolerance at price 4.

A trusted comparison of P and A settles the purchase. If all three historical signs match, the same comparison still suffices even though five source arrangements fit. The test assumes that a provenance check actually reveals whether the normalized error is shared. Evidence that two reports cite the same document would require its own error model.

## What the observations establish

The [previous study](../acquisition/README.md) specified a pooled probe, six optional responses and their costs, error radii, 15 menus, six tolerances and five squared norm caps. We kept those inputs. For each three-probe menu, probes in the same block of a partition share one normalized scalar error. Different blocks may take any simultaneous values in the unit box. Source assignments stay fixed, values may change arbitrarily over time, the gains are known and positive, and each probe has one source. One historical calibration supplies a sign per probe for free. Source values during calibration are ±1. Dividing out a global sign reversal gives four observed patterns.

The baseline used a deterministic error box. It made no probabilistic independence assumption. For coefficients $w_i$, positive radii $\eta_i$ and a source partition $\pi$, the worst error is

$$
E_\pi(w)=\sum_{C\in\pi}\left|\sum_{i\in C}\eta_iw_i\right|
\le \sum_i\eta_i|w_i|.
$$

Choose each block's error sign to match its inner sum to attain the bound on the left. The triangle inequality gives the right side, attained for separate sources. Sharing helps only where opposite signed contributions cancel. Aligned terms retain the full worst case. Nominal protection is exact, and reading errors can perturb even the protected output within the tolerance.

**Passive limit.** Unequal normalized readings rule out a shared block under this model. For any finite consistent history, three separate sources can reproduce each observed sequence exactly, then diverge on the next reading. Thus the robust maximum over compatible partitions equals the original box bound for every coefficient vector. This holds even with arbitrarily many matching samples, given unrestricted future variation. A distributional claim about confidence would require extra assumptions. The [code](study.py) checks an eight-round example, plus equality with all 450 prior decisions and coefficients for each historical pattern.

**Conditional identification.** If an external guarantee limits the menu to two sources, two different historical signs force two blocks and identify the partition. A uniform sign still leaves four partitions. Under that promise, 832 records admit a solution, compared with 772 without it. If the promise is wrong, 75 recommended readouts can violate the tolerance under three separate sources. These include choices that could be repaired by changing weights.

## Testing the shortcut and the cost of inquiry

The optimistic shortcut groups identical calibration signs, buys the least expensive feasible set under that grouping and chooses its minimum-norm coefficients. Of 888 recommendations, **145** fail the tolerance for at least one possible origin. This counts 288 violating record–origin pairs out of 4,950 compatible pairs. The different denominators count records and compatible worlds, respectively. These are exhaustive synthetic counts, with no empirical probabilities.

In three of those 145 records the robust and optimistic rules buy the same probes at the same price. For example, menu AB with matching signs, tolerance 3/100 and squared cap 3/4 yields optimistic weights $(1/3,-1/3,2/3)$ on P,A,B. Separate-source error is 1/25. The robust weights $(2/9,-2/9,7/9)$ attain 3/100 at the same price. Verifying the purchase alone misses the error.

We counted how many truthful pair comparisons a planner needs in the worst case. A planner may stop when one common purchase and coefficient vector attain every remaining world's minimum price, or every world rules out all purchases. A universal solution at a premium does not settle that question. Probe prices and comparison counts are separate resources.

| Minimum worst-case checks | Records |
| ---: | ---: |
| 0 | 1,658 |
| 1 | 121 |
| 2 | 20 |
| 3 | 1 |

In 1,726 records, settling the decision took fewer checks than identifying all source relationships. Learning the actual partition would enable purchases in 176 previously infeasible record–origin pairs and lower the price in 39 others. The scopes of [witness sufficiency](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) and [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) motivate target-relative tests. The decision problem here additionally includes costs, error limits and a fixed feature interface. The historical BFSS construction supplies the original pair of directions. No physical source-identification or neural editing behavior follows.

**Negative result.** Adaptivity never improved worst-case depth over the best fixed set of checks. There is a structural explanation for three probes. With a nonuniform sign pattern at most two partitions remain. With uniform signs, a first pair check leaves either two worlds where that pair agrees, or three where it differs. Any other pair separates the two agreeing worlds. If a depth-two adaptive tree works, take its second check from the differing branch, or any remaining check if that branch stops immediately. This also resolves the agreeing branch whenever needed. Depth zero or one is already fixed, and three fixed checks identify every partition. This argument assumes equal check costs and a stopping condition preserved when possibilities shrink. It does not compare average cost.

## Post-plan challenge to perfect sharing

Hold the partition known and allocate fraction $\lambda$ of each radius to its own private error, with the rest shared. Each component ranges independently over its box in the deterministic sense. For fixed coefficients the worst error becomes

$$
(1-\lambda)E_\pi(w)+\lambda\sum_i\eta_i|w_i|.
$$

The [sensitivity check](sensitivity.py) enumerated simultaneous signed corners and reoptimized for each of the 450 prior decisions crossed with five known partitions. The 2,250 cases per row exclude calibration multiplicities. The mixed model is separate from the sign-identification experiment.

| Private fraction | Feasible | Additional feasible vs box | Cheaper than box when both feasible |
| ---: | ---: | ---: | ---: |
| 0 | 1,081 | 116 | 26 |
| 1/10 | 1,055 | 90 | 26 |
| 1/4 | 1,000 | 35 | 18 |
| 1/2 | 983 | 18 | 14 |
| 1 | 965 | 0 | 0 |

In the opening example the difference error is $\lambda/10$, so the cheap purchase meets the tolerance exactly up to $\lambda=1/10$. A useful next test is whether available evidence can bound the **difference** error directly, even when the source assignment is unknown.

## Verification and reproduction

[Plan commit](https://github.com/etblink/relational-intelligence/commit/fbb275ddaec31c23ab317c6bdc1bf9a67ed83371) · [Summary](summary.json) · [Sensitivity output](sensitivity.json)

For each purchase and collection of worlds, impose the exact nominal response and all worst-error bounds on the same vector. Every single addition is independent of P as a feature row. Two additions leave one scalar parameter. The candidate intersects grouped linear inequalities and clips the norm minimizer to the feasible interval. The [reference](reference.py) uses a cross-product direction, raw source corners and every boundary candidate plus the free minimizer. All 5,760 distinct solver input checks agreed, including unrestricted source arrangements, audit cells and two-source controls. The coefficient cap is applied after minimizing squared norm. The adaptive recurrence uses one plus the smaller worst child depth over informative questions, with zero at every admissible stopping cell. Explicit depth-bounded tree enumeration agreed. Fixed sets were enumerated separately. These methods share inputs, authorship and stopping conditions.

In the CSV, keep identifiers as text. Positions 0,1,2 are P and the menu's two letters in order. Equal digits denote equal signs in signs and common origin in worlds. A dash in oracle_prices denotes infeasibility in the corresponding world. Blank purchase or weights indicate no solution. Nonempty coefficients follow P then the selected letters. unsafe_worlds applies to merge_equal. wrong_cap_unsafe_012 tests the solution under the two-source promise in the separate-source world. first_pair gives an optimal starting check when needed.

Run from the repository root with Python 3.12.16 as tested, standard library only.

~~~sh
set -eu
cd research/protected_edits/shared_errors
out=$(mktemp -d)
python3 study.py > "$out/decisions.csv" 2> "$out/summary.json"
cmp decisions.csv "$out/decisions.csv"
cmp summary.json "$out/summary.json"
python3 sensitivity.py > "$out/sensitivity.json"
cmp sensitivity.json "$out/sensitivity.json"
~~~

All three outputs reproduced byte for byte. Local same-author evidence only. No new Lean qualification, external review, model access, LAB-0, deployment or gate change.
