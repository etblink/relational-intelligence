# RI-WD-16 · When can a FIXED52 moment replace a withdrawn one?

20 December 2026 · Exploratory L1 · [#28](https://github.com/etblink/relational-intelligence/issues/28) · [Prospective plan](PLAN.md) · [Exact outcomes](results.json)

**A surviving entry can repair the missing one at the single-column stage. Applying the same substitution at the final stage gives nine times the correct value.** The stage and the source of an equality belong with the claim. The calculation uses the real FIXED52 moment providers under a simulated withdrawal. No archived result was found erroneous.

## What survived

The [mathematics record](https://github.com/etblink/math/blob/2ccbd0cd12de776adc1620baa591a7a110dca4b8/research/computational/python-first-20261124/bfss-physical-implication/FIXED52_WEIGHTED_MOMENTS_2026_12_19.md) compares nine independent columns and a determinant generating function. Write G as the sum of n outer products of independent three-component Gaussian vectors with coordinate variance 1/2. Entries are ordered 00,11,22,01,02,12. At total degree d use scaled expectations J = 2^d E[monomial], equivalently variance one.

At n = 1, G01² and G00 G11 expand to the same product of coordinates. That identity follows from the definition without consulting either stored value. For general n, cross terms in the off-diagonal square average to zero, leaving J = n. The diagonal product has J = n² by independence. At n = 9 the unscaled answers are 9/4 and 81/4.

| Intervention | Affected final indices | Unaffected |
|---|---:|---:|
| Remove the one-column G01² input everywhere | 1,435 | 10,941 |
| Remove both inputs with the same labeled coordinate powers | 2,351 | 10,025 |
| Supply the wrong G00² input instead | 1,435 | 10,941 |

For every layer from two through nine, the predicted affected set matched the direct rebuild. An output must contain a removed multi-index componentwise and have even coordinate powers. This is sufficient because the residual can occupy a second column, all others can be empty, and all surviving contributions are positive. Suppressing omitted terms measures dependency. The resulting partial sum is not an estimate of the true value.

The [selective replay](check.py) inserts the surviving value, reconstructs the relevant binomial splits, and refreshes only that set. It agrees with a clean rebuild at every layer and with all 12,376 determinant results including the three labeled scale powers or zero sentinel. It refreshes 11,481 of 30,870 nonzero table cells after forming the partial tables. These counts exclude identifying dependencies, building the partial tables and validation. They do not measure runtime savings.

A missing row and an invalid source are different interventions. Both rows use the same one-column routine. Removing the labeled coordinate product removes the local same-product repair. The determinant routine still obtains the full final table without consuming either row. It shares the target distribution, entry conventions and mathematical normalization. Withdrawing those premises would require a fresh justification. The test does not establish that every other repair fails.

## Follow-up on the equalities

The [follow-up](FOLLOWUP.md) arose after inspecting the first outputs. Among the 3,430 nonzero indices, group by the three labeled coordinate powers of the single-column monomial. This gives 364 groups and 32,860 unordered within-group pairs. At nine columns 29,668 pairs differ. All 3,192 matches have identical polynomials in n. Of these, 378 follow from color permutations of the original entries and 2,814 go beyond that comparison. The scope is degree at most 11 in this model. The counts do not establish a general test based on n = 9 alone.

One example is G02² G12² versus G22 G01 G02 G12. In variance-one coordinates, condition on the third color vector z. For the first expression, averaging over the two independent other vectors gives ‖z‖⁴. For the second, averaging their three inner products gives ‖z‖², with the extra G22 supplying another ‖z‖². Both scaled expectations equal n(n+2). The equality concerns averages. Taking two orthogonal unit vectors and their sum as z distinguishes the expressions pointwise.

Two methods checked the dependence on n.

1. [Polynomial recursion](polynomial.py) adapts the [WD-02 coordinate argument](../fixed52_moment_dependency/README.md#mathematical-bridge-and-checks) with n in place of nine. In variance-one units, take out a factor Gij. Gaussian integration by parts contributes n times the residual moment when i = j. For each remaining edge incident on i, replace that endpoint by j, counting both ends of a loop. These terms all drop one degree. The [covariance source](https://github.com/etblink/math/blob/2ccbd0cd12de776adc1620baa591a7a110dca4b8/research/computational/python-first-20261124/bfss-physical-implication/local-exact/BFSSFixed52CovarianceMoments.lean) is for nine copies. Extending the elementary argument to n copies is an additional mathematical step here.
2. [Finite differences](newton.py) use the original column recurrence through 11 columns, with the empty matrix supplying n = 0. Expanding d factors by their column choices and grouping by occupied columns gives a polynomial of degree at most d. Thus 0 through 11 determine every polynomial in this test. The two methods gave identical exact table digests across 136,136 values at positive column counts and the same pair counts.

### Reuse boundary

A further post hoc check grouped by sorted coordinate powers and the full polynomial. On the complete nonzero domain this reduces 690 permutation classes to **415 representatives**. Reattaching the original labeled scaling powers and handling parity zeros reconstructed every determinant output. The key itself requires mathematical work. No claim of minimality, faster evaluation, reduced proof effort or general covariance follows. WD-02's 684 classes concern the smaller set actually requested by its consumer. Comparing 415 against 684 would mix domains.

Keep the counterexample as a regression check. If a claim needs a pointwise equality, matching Gaussian moments cannot supply it. For a scalar moment with the same assumptions, a surviving polynomial identity can. [WD-15](https://github.com/etblink/relational-intelligence/tree/55a32227fabb17152d13e15830ee9f1db153b345/research/provenance/read_timing) assumed an independent relationship check. Here the one-column identity is derived separately, while trust in the implementation of the coordinate moments remains shared.

## Structural follow-up

The [three-vector classification](structure/README.md) explains all 2,814 additional identities directly from exponents. Independent angular permutations account for 1,350 and a conditional average accounts for 1,464. It provides an algebraic grouping rule before evaluation. The converse requires agreement across dimensions and matching radial powers.

## Reproduction

Python 3.12.16 with assertions enabled. Use the byte-preserving [local-exact directory](https://github.com/etblink/math/tree/2ccbd0cd12de776adc1620baa591a7a110dca4b8/research/computational/python-first-20261124/bfss-physical-implication/local-exact/) at etblink/math revision `2ccbd0cd12de776adc1620baa591a7a110dca4b8` as SRC. Only [the column source](https://github.com/etblink/math/blob/2ccbd0cd12de776adc1620baa591a7a110dca4b8/research/computational/python-first-20261124/bfss-physical-implication/local-exact/fixed52_column_moments.py) and [the determinant source](https://github.com/etblink/math/blob/2ccbd0cd12de776adc1620baa591a7a110dca4b8/research/computational/python-first-20261124/bfss-physical-implication/local-exact/audit_mgf_integral.py) are needed. The scripts check pinned SHA-256 values before executing reviewed prefixes. The unmodified comparison also passed with a temporary single-member ZIP containing the pinned determinant script under replay/. No owner archive is needed here.

~~~sh
set -eu
out=$(mktemp -d)
python3 check.py "$SRC" > "$out/results.json"
python3 polynomial.py "$SRC" > "$out/polynomial.json"
python3 newton.py "$SRC" > "$out/newton.json"
for f in results polynomial newton
do
  cmp "$f.json" "$out/$f.json"
done
~~~

[Polynomial output](polynomial.json) · [Column interpolation output](newton.json) · [Original weighted moment receipt](https://github.com/etblink/math/blob/2ccbd0cd12de776adc1620baa591a7a110dca4b8/research/computational/python-first-20261124/bfss-physical-implication/fixed52_weighted_moments_receipt_2026_12_19.json)

Same-author computational checks. No new Lean replay, native qualification, model run, LAB-0, change to etblink/math or conclusion about the physical kernel. The actual weighted margin was outside this experiment.
