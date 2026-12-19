# RI-WD-04 · Which evidence can expose a hidden restriction?

19 December 2026 · Exploratory L1 · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Plan](https://github.com/etblink/relational-intelligence/commit/a78477810414599fa54517c1b66db4b63262ea32) · [Frozen planner](https://github.com/etblink/relational-intelligence/commit/c8703e66a6bd94c15986251dba6094a172cf90e6) · [Primary receipt](receipt.json) · [Order comparison](joint.json)

**A complete check of each change in isolation can miss every interaction between two groups.** On the [RI-WD-03](../criterion_repair/README.md) example, the planner found an explicit hidden restriction that agrees with every individual check. It then located four combined checks that close the gap if the hidden restriction is at most quadratic and the judgments are reliable.

## What changed since the previous study

The [archived BFSS pair](../../protected_edits/README.md) supplied a synthetic task with six signed contributions to two responses. The earlier learner recovered a candidate rule. It requires the first three contributions to sum to zero and the last three to sum to one. Here the rule is fixed. We ask whether any point it accepts should be vetoed. False rejections outside the candidate plane are outside scope.

Write z for a change from the old anchor (0,0,0,1,0,0). On the candidate plane each triple of z sums to zero. A unit transfer increases one coordinate by one and decreases another by one. The planner generates only changes ending on the plane. It asks a simulated judge whether the resulting point passes a further, unknown condition p(z) = 0. The degree ceiling is a supplied assumption. No information about the coefficients enters the planner.

Consider the potential veto p(z) = z₁z₄ using **zero-based indices**. With one transfer on the plane, only one triple changes. All twelve signed moves and the anchor pass. Moving (−1,1,0) in each triple simultaneously makes p equal one. The single-transfer evidence fits both the original rule and the stricter rule. The planner produced this polynomial and a distinguishing point from its null space.

## Minimum additional evidence

One independent judgment at the anchor or a single transfer costs one unit. Moving two units costs two. These are experimental prices. The following minima concern the cost of certifying the full plane **if every answer passes**. A single reliable rejection can refute that claim earlier.

| Trusted evidence already available | Quadratic new calls | Quadratic cost | Cubic new calls | Cubic cost |
|---|---:|---:|---:|---:|
| No previous judgments trusted | 15 | 19 | 35 | 57 |
| Anchor and four actual approvals from RI-WD-03 | 10 | 14 | 30 | 52 |
| Anchor and all twelve signed single transfers | 4 | 8 | 22 | 44 |

For the middle row the quadratic plan buys six additional individual checks and four combined checks. The three actual rejections in the earlier seven-question schedule lie outside the candidate plane. Inferences made under its affine assumption supply no new observations. In the last row the four combined checks are all ways of moving one unit from position 0 to 1 or 2 and one from position 3 to 4 or 5. Each checks one cross term after the individual effects are known.

The full permitted menu contains 73 distinct points costing 133 units from scratch. The planner returned unresolved when the optimal budget was shortened by one unit in all six cases. It supplied a surviving alternative each time. With no reliable source it also withheld approval.

## Why the bounds hold

Eliminate one coordinate per triple. Over four free rational coordinates, degree at most d has D = binomial(4+d,d) monomials. A reliable pass gives a linear homogeneous constraint on their unknown coefficients. For the all-pass question, target zero is determined exactly when the evaluation rows span the coefficient dual. A rank gap admits both the zero polynomial and a nonzero polynomial vanishing on all observed points. The latter differs somewhere because the field is infinite. The planner searches a grid of d+1 values per coordinate to produce a witness.

This applies the [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) results determines_iff_ker and defect_iff to the linear evaluation map, with the identity on coefficients as target. Binary answers supply linear equations only on the pass branch. A failure is sufficient to stop. No theorem about unrestricted nonlinear identification follows from the donor.

Let r₀ be the rank already trusted and r₁ the rank available at price one including the anchor. There must be at least D−r₀ new rows, at least D−r₁ of which must cost two. The minimum attainable cost is therefore

$$
(D-r_0)+(D-r_1).
$$

This lower bound applies even to adaptive questioning along an all-pass transcript. Ascending price and retaining independent rows attains it because the price-two menu reaches full rank. For quadratics D is 15 and r₁ is 11. The four missing directions are exactly the products of one free coordinate from each triple. For cubics D is 35 and r₁ is 13.

[planner.py](planner.py) uses rational elimination in coordinates 1,2,4,5. [audit_evidence.py](audit_evidence.py) builds the menu again by summing physical unit transfers and checks ranks in coordinates 0,1,3,4 with SymPy. For every selected new question an inverse-matrix column gives a polynomial passing all other questions, including redundant prior approvals, and failing that question. The two checks are same-author implementations.

## When certificates fail

| Deliberate challenge | Outcome |
|---|---|
| Four individual cross terms | All invisible to single transfers. The four combined questions detected them all. |
| Shared omission in inherited evidence | With p = z₀(z₀+1), two inherited approvals are false. Every new question in the reuse plan passes. Dropping trust in the old answers finds a violation at cost 11. |
| Underestimated degree | The cubic z₁z₄(z₁−1) passes the quadratic schedule. Using the cubic plan detects it at cost 38 with the same trusted approvals. |
| No justified degree ceiling | The product of z₁−i for i from −2 to 2 vanishes on all 73 allowed points. At (−3,3,0,0,0,0) it equals 120. |

The last example also defeats an unrestricted guarantee with perfect answers. The full menu can certify its own finite domain by exhaustion. Extending assurance beyond that domain requires additional structure. Reliability and degree are inputs to this study. A real system must justify them separately.

## Which question should come first?

The [follow-up](https://github.com/etblink/relational-intelligence/commit/d43aae7faed622983ba3d7ff5de0ac26bc9fc6c4) was specified after the primary results. It targets the four observed cross terms. [joint_first.py](joint_first.py) chooses a cheapest point maximizing how many of those terms are nonzero, then continues with the frozen planner. It selected (0,−1,1,0,−1,1).

With the five trusted prior approvals, this question detected each isolated cross term at cost 2. The original order spent 8, 10, 12 or 14. Both schedules certified the clean case with ten calls at cost 14. Across all 80 nonzero mixtures with coefficients −1, 0 or 1, the new order detected **62 earlier and 18 later**. The latter canceled at the first point and cost two extra units each. The complete procedure caught every mixture. These are designed cases with no assumed frequency in use.

Use the joint question as an early challenge when interactions are the concern. A pass there still leaves work to do. Carry the assumptions about the source and function class with the result, and withdraw the certificate when either loses support.

## Replay and scope

Run here with Python 3.12.16, SymPy 1.14.0 and Node 24.24.0. Keep assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
node ../../quantum_information/bfss_witness_scrambling_check.js > "$out/bfss.json"
cmp "$out/bfss.json" ../../quantum_information/bfss_witness_scrambling_results.json
python3 ../criterion_repair/followup.py > "$out/previous.json"
cmp "$out/previous.json" ../criterion_repair/followup.json
python3 audit_evidence.py > "$out/evidence.json"
cmp "$out/evidence.json" receipt.json
python3 joint_first.py > "$out/joint.json"
cmp "$out/joint.json" joint.json
~~~

Both earlier receipts are pinned by SHA-256 in the audit. The original source replay, seven-question follow-up and both new receipts matched byte for byte. No new Lean replay, independent scientific review, model experiment, donor change or qualification. The investigator supplied the polynomial family, the observation menu, the cost rule and the simulated source. The planner chooses witnesses and recognizes gaps within those limits.

**Open question.** Can an accessible, independently justified structural constraint on a real calculation support a degree ceiling or a smaller interaction family? Without such evidence the appropriate output is a conditional result or a counterexample.
