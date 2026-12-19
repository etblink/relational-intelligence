# RWSP-04 | When is a difference enough?

18 December 2026 Pacific · Provisional L1 mathematics · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/aaa87eed266870236d190d5c624381c870207c21) · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Decisions](decisions.csv) · [Totals](summary.json)

**A bound on relative drift can justify a protected linear response without identifying the sources.** The guarantee depends on evidence about future variation. A single simultaneous calibration supplies the starting difference and leaves that variation unknown.

## A sharp threshold

P reads X + Y and A reads X. With weights (1, −1) we preserve X and change Y by one in the nominal response. Squared coefficient norm is 2. A costs 1. Both readings have absolute error at most 0.05. The direct reading B costs 4 and has error at most 0.01.

Suppose the only archived comparison retrieved gives residual difference $d$ for P minus A. A common reference offset cancels. If the absolute change in that difference is bounded by $h$, the exact interval for the error in P minus A is

$$[d-h,d+h] \cap [-0.10,0.10].$$

Every value in the intersection is attainable by splitting it evenly with opposite signs. An empty intersection signals incompatible assumptions. With $d=0$, the worst absolute error is $\min(h,0.10)$. At tolerance 0.01 and squared norm cap 2, $h=0.01$ permits price 1. At $h=0.011$ the same subtraction fails and B still works. Without any drift evidence the same historical match permits future errors (0.05, −0.05) and (0.05, 0.05).

One possible warrant for $h$ is a bound on each channel's private change after allowing arbitrary motion common to both. The sum of the two private bounds suffices by the triangle inequality. Establishing that premise for an actual system remains open.

## What changed across the frozen cases

Each row repeats the same 450 [RWSP-02 decisions](../acquisition/PLAN.md) with three simultaneous calibration records. The baseline admits 579 of the 1,350 cases in each row. New and cheaper are disjoint. The last column checks the 873 choices made assuming zero drift against each stated drift bound. It counts possible tolerance violations, with no probability distribution or measured failure rate.

| Drift bound | Feasible with all comparisons | Newly feasible | Lower price for an already feasible case | Zero-drift readout can fail |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 873 | 294 | 142 | 0 |
| 0.01 | 793 | 214 | 106 | 134 |
| 0.02 | 715 | 136 | 74 | 245 |
| 0.05 | 626 | 47 | 25 | 380 |
| 0.40 | 579 | 0 | 0 | 445 |

**Even the same purchase may require different weights.** At drift 0.01, seven of the 134 exposed choices still have the optimal purchase. For menu AE, calibration 1, tolerance 0.03 and squared norm cap 1, the zero-drift weights (1/2, −1/2, 1/2) on P,A,E admit errors (−0.05, −0.035, −0.055) giving absolute output error 0.035. The adjusted weights (5/8, −5/8, 3/8) bring the worst error to 0.03. No single comparison suffices there.

## How much evidence was necessary?

For a feasible case count the smallest subset of historical comparisons permitting the full-information price. For an impossible case count the smallest subset excluding success under **every compatible completion** of the missing contrasts. Zero means a conclusion is available before any retrieval. The counts are retrospective. No policy is assumed to know which comparison to request first. Retrieval costs are separate from live prices and have no assigned monetary value.

| Drift | Feasible, 0 | Feasible, 1 | Feasible, 2 | Impossible, 0 | Impossible, 1 | Impossible, 2 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 437 | 360 | 76 | 360 | 27 | 90 |
| 0.01 | 473 | 258 | 62 | 360 | 75 | 122 |
| 0.02 | 505 | 192 | 18 | 360 | 140 | 135 |
| 0.05 | 554 | 72 | 0 | 378 | 221 | 125 |
| 0.40 | 579 | 0 | 0 | 432 | 225 | 114 |

The three templates generate test cases. They impose no prior restriction on missing historical values. Thus at 0.40 the observed templates all recover the box, but some unseen histories could still tighten it. A failure with no retrieval only establishes that the unrestricted box is too large for the requested guarantee.

**A channel can help without being purchased live.** With menu BD, equal historical residuals, drift 0.01, tolerance 0.02 and squared norm cap 1, the cheapest choice without retrieval or with any single comparison is B at price 4. Two comparisons establish that P and D each lie within 0.01 of B's residual, itself bounded by 0.01. Averaging P and D now works at price 3. This relies on a joint error model for all potential readings, including the unused B. It fails as a justification if B's bound only holds when bought.

## Derivation and scope

[RWSP-01](../README.md) supplies the ordered [BFSS-derived witness coordinates](../../quantum_information/BFSS_WITNESS_SCRAMBLING.md) X,Y and [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) supplies the nominal factorization test. We keep the target (0,1) on those coordinates. This extends the local readout question motivated by [Yao in RWSP-01](../README.md) to uncertain observations. The synthetic probes, prices, noise, reference and drift law are additional assumptions. Protection is exact for nominal inputs. Noisy output deviations are subject to the tolerance. [RWSP-03](../shared_errors/README.md) tested source arrangements with normalized errors. Here the relation concerns differences of absolute residuals. For example at zero drift and zero contrast two unequal-radius readings can have the same absolute error, limited by the smaller radius. The two studies use different evidence and cannot rank the two methods against each other.

Write $s_i$ for historical residuals, $e_i$ for current errors and $r_i$ for current radii. Assume a simultaneous reference with known nominal contrasts and a uniform bound on change for **every pair**. Within each connected component of retrieved comparisons,

$$|e_i|\le r_i,\qquad |(e_i-e_j)-(s_i-s_j)|\le h.$$

Paths reconstruct historical contrasts exactly. The prospective bound on an inferred pair comes from the every-pair premise. Edge-only drift limits would generally accumulate along a path. The range of $e_i-s_i$ in a component is at most $h$ exactly when a common offset $k$ exists with

$$e_i\in[-r_i,r_i]\cap[s_i+k,s_i+k+h].$$

Unknown historical component shifts can align these intervals across components, so the product of the component sets is exact. At fixed offset a linear extremum is attained at a box corner. As the offset varies, endpoint functions are piecewise affine. Checking the feasible endpoints and all switches suffices. The reference implementation instead intersects triples of bounding planes and checks every candidate. Empty uncertainty is rejected before use.

For each live subset project the joint error set to its readings. With P and one option the nominal equations fix the weights. With both options the solutions lie on a line. Intersect that line with the error inequalities, then take the nearest point to the origin to check the squared norm cap. The second method uses a cross product and tests the unconstrained optimum and all boundary candidates. Rank purchases by price, count and alphabetical ID.

### Certifying impossibility with missing comparisons

[The certificate calculation](evidence.py) can use all three channels because unused coefficients may be zero. For fixed weights, each signed worst error is a concave piecewise linear function of the historical contrasts. Indeed, convex combinations of errors feasible at two histories remain feasible at the interpolated history. Applying this to optimizers gives concavity. The bounded polyhedral constraints give the piecewise linear form.

- With one contrast known, set one historical coordinate to zero and vary the remaining free coordinate over its full compatible interval. For fixed weights, each signed worst error at an interior point is at least the smaller of its endpoint values. If both signs pass inside, each must pass at some endpoint, possibly opposite endpoints, with the same weights. Test all four assignments by interval intersection and the norm cap. A passing same-endpoint pair gives a witness. If only crossed assignments survive, subdivide. Exhausting the depth limit aborts the run and never counts as impossibility.
- With no contrast known, the two free contrasts occupy a polygon defined by $|s_i-s_j|\le r_i+r_j+h$ from the common offset test. If fixed weights succeed inside, take one supporting affine upper bound tight there for each signed worst error. In two dimensions there is a nonzero direction with both slopes nonpositive, including when they are opposite. Follow it to the boundary. The same weights still work. Thus testing saturated pairs suffices. Negating the history and errors preserves the absolute guarantee, so one orientation per pair suffices.
- Two comparisons recover every contrast. A complete failure needs both precisely when every single observed contrast still admits some successful completion.

## Reproduction and limitations

Run from this directory with Python 3.12 and the standard library, keeping both [upstream](../acquisition/PLAN.md) [inputs](../acquisition/decisions.csv) in place as at [the base commit](https://github.com/etblink/relational-intelligence/commit/d916891b4f4ac1f38be7ee6740cf05e32fd2781c).

```sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/decisions.csv" 2> "$out/summary.json"
cmp decisions.csv "$out/decisions.csv"
cmp summary.json "$out/summary.json"
```

[study.py](study.py) and [vertices.py](vertices.py) agreed on 8,982 distinct solver inputs and checked 1,125 uncertainty configurations. Replayed the original choices and weights, common offset invariance, drift and information ordering, box recovery, incompatible evidence, the subtraction boundary and the unused-channel case. Verified the possibility test against every successful record and repeated the negative counts with the two options reversed. The interval argument and implementations share authorship. No independent review or new Lean qualification is claimed.

During development the missing-contrast calculation initially passed a mutable list to the vertex cache. Converting it to a tuple fixed the exception. Plain midpoint subdivision then hit its depth limit near an exact AB boundary at 1/200. Prioritizing grid knots before ordinary bisection resolved it. The interval exclusion still covers continuous histories. No unresolved branch was counted. The original 6,750 purchase, weight, risk and feasible comparison records were unchanged when the impossibility counts were added.

CSV calibration IDs 0, 1, 2 follow the [plan](PLAN.md) in order. P_first, P_second and options_link name the retrieved pairs. Purchase columns omit free P. Blank purchases indicate no guarantee at that information level. Weights begin with P. A blank comparison count means the other verdict applies. Risk uses the frozen zero-drift weights under the actual bound.

No model access, weight change, LAB-0, donor edit, paid compute, gate change or deployment. The next question is what independently checkable evidence can bound relative drift over the intended time and operating range. Until such evidence exists, retain the box guarantee or abstain.
