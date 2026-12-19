# RI-WD-05 · Does the rule fail, or could a report be wrong?

19 December 2026 · [L1 tracker](https://github.com/etblink/relational-intelligence/issues/28) · [Prospective plan](https://github.com/etblink/relational-intelligence/commit/0c9393a031ce596e7874fd1538c0a7e17349e624) · [Frozen diagnostic](https://github.com/etblink/relational-intelligence/commit/530a668dafedb6bccc6e8e013741c648497ff786) · [Primary results](results.json) · [Distance receipt](distance.json)

**On the earlier cubic example, changing fewer than eight of the 73 answers can never produce a quadratic explanation.** On a second example one rejection could be either a genuine exception or a reporting error. One targeted, trustworthy recheck settles that case. The procedure gets only the answers and coordinates, with no indication of which challenge or error is present.

## What can be decided

Use the [RI-WD-04](../evidence_adequacy/README.md) plane and its 73 permitted displacements. The first three coordinates sum to zero, as do the last three. Indices start at zero. A proposed explanation is a rational polynomial p of total degree at most two. An answer is positive precisely when p vanishes. The decision is whether **some** such p reproduces all true labels on the menu. Passing establishes compatibility on those points. Rejecting excludes this entire family, subject to the reporting assumptions.

Allow at most one observed answer to differ from truth. Every location is eligible, and no error is possible as well. A recheck gives the true answer at a single chosen location. Its price is one for the anchor or an individual transfer and two for a double transfer. These are synthetic judgments and prices. The investigator supplied the family, the scope of possible errors and the access rules.

## A diagnostic with checkable answers

[diagnose.py](diagnose.py) represents a point by its row of monomials in four free coordinates. Each pass gives a linear equation on the coefficients of p. Every failure requires a nonzero evaluation.

1. If a failed point's row lies in the span of the passing rows, those passes force that point to pass. The certificate provides the exact linear combination.
2. Otherwise take a basis of the polynomials vanishing on the passes. At each failed point at least one basis member is nonzero. Combining the basis with weights 1, t, t², … yields a nonzero polynomial in t at each failed point. Finitely many roots cannot exhaust the integers. The program searches past the combined root bound and returns explicit coefficients fitting every answer. The all-pass case admits the zero polynomial.

This applies [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md)'s kernel and factorization results to evaluation at one point given the passing evaluations. The simultaneous avoidance argument uses the infinite field separately. The [earlier assumption study](../../assumption_inquiry/README.md) motivates testing joint failures. The [source-group conflict study](../../quantum_information/RI_CONFLICT_REPAIR_RESULTS.md) motivates retaining alternative explanations. Here a mistaken bit is reversed, whereas withdrawing a constraint entirely would provide less information.

## Which reports need checking?

Compute the compatibility verdict for the observed table. Flip each answer in turn and retain the locations that reverse the verdict. Ask about those locations in increasing cost order. A discrepancy consumes the entire error allowance and gives the opposite verdict. If all agree, any remaining possible error preserves the answer. With insufficient budget, return unresolved and point to a still-decisive location.

The worst-case total price is minimal for a given observation under these rules. On the path where every recheck agrees, skipping any decisive location leaves two possible truths with different verdicts and identical replies. Hence each such check is necessary on that path. The procedure meets this lower bound. This argument does not optimize expected cost or the CPU time for computing the possible verdicts.

## Primary results

[The audit](audit.py) tested eight constructed functions, each clean and with each of 73 possible single inversions. Identical reports remain in the trial counts. The learner never sees the generating function. We also tested the compatibility of each clean table at degree ceilings zero through four.

| Result | Count |
|---|---:|
| Trials including repeated observations | 592 |
| Distinct observed tables | 513 |
| Wrong decisions if every report were trusted | 328 |
| Trials settled without a recheck | 218 |
| Wrong decisions after targeted rechecks | 0 |
| Distinct table and degree certificates verified | 18,586 |
| Possible true tables checked across the 513 observations | 37,962 |
| Ambiguous observations left unresolved one unit below the required worst-case budget | 296 |

The raw verdict wrongly excluded quadratics in 327 trials and wrongly accepted compatibility in one. The total recheck price was 3,785 units versus 78,736 for checking every position. This difference is specific to the challenge mix. It excludes the original collection cost and computational work. Most trials intentionally contain one mistaken answer. These ratios do not estimate field performance.

The audit checked every fitting polynomial by direct substitution and checked contradictions in a different coordinate chart. Every possible underlying table at distance zero or one from each observation was scored. The policy made the right compatibility decision in all those cases. This does not imply it located every reporting error. Many errors leave the verdict unchanged.

## Three different outcomes

- **One isolated rejection.** At (−2,2,0,0,0,0), a real higher-degree exception and a single erroneous report against the all-pass rule produce the same observed answers. This location alone is decisive. Rechecking it for two units resolves compatibility. A second source that simply echoes the error produces the wrong verdict.
- **The cubic interaction.** The earlier hidden condition z₁z₄(z₁−1) = 0 passes at 65 points and fails at eight. All 74 tested reports generated from it rule out a quadratic even after allowing one further correction. A cubic fits the clean table. Its exact generating expression is not identified.
- **All 73 answers positive.** The zero polynomial and the previously constructed degree-five exception outside the menu give identical data. If a single report may be wrong, every one of the 73 locations can reverse compatibility. Full rechecking is necessary on the all-agree path. Even then the answers say nothing conclusive about a hidden exception outside the menu.

The two-error control also gave a false exclusion. When the truth was all-pass but two extremes were reported as failures, the one-error procedure confidently rejected the quadratic family without rechecking. The reverse experiment happened to produce the right verdict. These controls violate the stated promise.

## Why exactly eight answers must change

This [post-primary analysis](https://github.com/etblink/relational-intelligence/commit/463e8cc937012e021bb9dea4478b91b549e1e696) addresses one specific clean cubic table. The following argument proves the bound. [distance.py](distance.py) checks the finite geometry, attainable supports and distances.

The menu is the union of two 19-point single-triple planes sharing the origin, plus 36 pairs of signed unit transfers, one per triple. The cubic passes on all 37 single-triple points. Write Q for a potential quadratic explanation.

**Restriction to one triple.** The 19 points lie on five parallel lines of sizes 3, 4, 5, 4, 3. A nonzero bivariate quadratic can vanish identically on at most two such lines. With k full lines, remove their linear factors. The remaining lines have at most 2−k roots each. For k = 0, 1, 2, the respective upper bounds on zeros are 10, 9, 9. Thus a nonzero restriction disagrees with the cubic on at least nine points. Any quadratic within eight disagreements must vanish identically on both planes.

**Interactions only.** The remaining polynomial is bilinear in the two triples' free coordinates. Each triple has six nonzero directions along three distinct lines. For a nonzero bilinear form at most two first directions annihilate the entire other side. For each of at least four surviving directions, at most two second directions are killed. Thus it rejects at least 16 joint points. Only eight are rejected by the cubic, so at least eight answers differ. The zero form also differs at eight.

**Equality.** To reject exactly 16 joint points the form must have a nontrivial left kernel. It then has rank one, with one of the three direction lines killed on each side. The nine possible rectangles give distances 8 once, 16 four times and 20 four times. The unique closest nonzero pattern is given by z₁z₄. Together with the all-pass pattern there are exactly two closest quadratic label tables. One changes the eight failures to passes. The other changes eight different passes to failures. The receipt lists both sets of points.

For the **observed clean cubic table**, up to seven mistaken answers still cannot rescue a quadratic. For a **possibly corrupted report of that cubic**, allowing errors on both sides is different. A report four flips from each of the cubic and the all-pass tables makes them indistinguishable under a four-error allowance. This is the first overlap, by the triangle inequality. The implemented policy assumes at most one error.

## Reproduction and limits

Run in this directory with Python 3.12.16, SymPy 1.14.0 and assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
python3 audit.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 distance.py > "$out/distance.json"
cmp distance.json "$out/distance.json"
~~~

Both receipts replayed byte for byte. The first secondary check incorrectly expected at least ten disagreements on an individual plane. The five-line bound with zero full lines gives at most ten **zeros**, hence at least nine disagreements. The assertion was corrected before accepting the distance calculation. Nine suffices for the eight-change argument.

This is same-author exploratory L1 work on synthetic labels tied to the archived BFSS coordinates. There was no model intervention, physical measurement, mathematics repository edit or new Lean qualification. The procedure can challenge a supplied family using observations. Autonomous choice of a trustworthy source, an error allowance or the appropriate family remains open. An immediate next test is whether independent provenance can justify treating reports as separate, especially when one shared cause can corrupt several answers.
