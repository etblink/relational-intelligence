# RI-LEAN-07 · First-power Gram transfer

[Plan](RI_LEAN_07_PLAN.md) · [Structure](../provenance/fixed52_column_transfer/structure/README.md) · [L1 tracker](https://github.com/etblink/relational-intelligence/issues/28)

## R1 · Conditional table equality

[Commit](https://github.com/etblink/relational-intelligence/commit/45d0f0c3538930d4f247f457e94d8ad3c977f547) · [Strict run 50723233390](https://github.com/etblink/relational-intelligence/actions/runs/50723233390/job/156520089976) passed. Lean 4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52), archive checksum verified, Std, warnings as errors, separate compiled import. The report for RIGram.forward and RIGramConsumer.triangle and weighted lists only propext. RIGram.radial and degree also use Quot.sound. No admitted proof or unlisted axiom appeared. This run did not use a separate kernel replay tool.

In order 00,11,22,01,02,12 the [theorem](RI_LEAN_07_Gram.lean) proves
`J(p,q,r+1,1,y,z) = J(p,q,r,0,y+1,z+1)`
for every natural-valued table satisfying the two stated pivot laws. Induction on p matches the remaining terms exactly. Both sides have the same labeled radial degrees and total degree.

Run `python3 -B research/formal/RI_LEAN_07_check.py` from the repository root. Python 3.12.16 returned the following against the pre-existing [polynomial evaluator](../provenance/fixed52_column_transfer/polynomial.py).

```json
{
  "counts": {
    "instances_per_pivot": 8008,
    "nonzero_rewrite": 308,
    "rewrite": 2002
  },
  "n9_replacement": 99,
  "n9_triangle_with_diagonal": 99,
  "n9_triangle_without_diagonal": 9,
  "through_degree": 11
}
```

This exhausts targets of total Gram degree at most eleven with each specified pivot, including zero coefficients. The evaluator selects the first available pivot, so the tests share mathematics and sometimes the pivot itself. They check consistency and implementation scope. They do not discharge the Lean hypotheses.

**Negative control.** At variance one the unweighted triangle has expectation n, while the weighted triangle and its replacement have expectation n(n+2). At nine rows and variance 1/2 these become 9/8 and 99/16 by degree scaling. The angular first-power rule alone cannot justify deleting a Gram edge. The diagonal factor or an independently justified radial rearrangement is necessary.

**Scope.** The converse within matched even radial multisets remains an analytical argument. A global converse already fails for the variance-one moments of G00 and G01², both n. No inference about the full physical calculation, proof of all representative routes, gate transition or independent human review follows from R1.

## R2 · Gaussian integral

[Run 50725930645](https://github.com/etblink/relational-intelligence/actions/runs/50725930645) failed after verifying the generated source digest. Lean rejected the optional display setting `pp.width` before checking the proof. Removed that flag.

## R3 · What the literal move misses

[Pre-count plan](https://github.com/etblink/relational-intelligence/commit/5b3d437e66a29a58001d63f0963e2a1e160e280b) · [Coverage code](RI_LEAN_07_routes.py) · [Reference](../provenance/fixed52_column_transfer/README.md)

**Correction.** The first run stopped at my incorrect assertion of 684 permutation classes. That count covers the 3,405 indices read by WD-02. The complete nonzero domain has 3,430 indices in 690 permutation classes, as recorded by WD-16. I corrected the baseline, retaining the original plan. Both graph components and distinct least orbit members give 690. All subsequent counts below use the full domain, including the constant.

For natural exponents in entry order 00,11,22,01,02,12 and total Gram degree through eleven, join each nonzero vertex to every color permutation and to its R1 replacement whenever the 01 exponent is one and the 22 exponent is positive. Edges can be traversed either way. Including permutations allows the single edge to occupy any position. This leaves **523 components**. Among the 1,464 first-power pairs with equal labeled radial degrees, 1,050 are connected and 414 are disconnected.

The first disconnected pair is (0,0,2,3,1,1) and (0,1,0,0,4,2). Both have radial degrees (4,4,6). In the first monomial neither unit edge has a diagonal at its opposite vertex. No choice of color labels fixes this. The second monomial can reverse a move, but that cannot reach the first.

### Carry the missing factor

Let F be homogeneous of coordinate degree e in column a. Apply scalar Gaussian integration by parts at variance v to each coordinate times F and sum over that column. The derivatives hitting the coordinates give n copies of F, and Euler's homogeneous identity contributes e copies. Thus

$$
E[G_{aa}F]=v(n+e)E[F].
$$

Strip the diagonal powers one at a time. Keep the factor from each step. Permute the remaining edge powers into sorted order. For a bare unit edge followed by y,z, R1's literal move in Gaussian form and the diagonal identity give

$$
v(n+y+z)E[G_{01}G_{02}^yG_{12}^z]=E[G_{02}^{y+1}G_{12}^{z+1}].
$$

For positive variance and positive dimension this factor can be divided out. In the example at v=1 the first monomial contributes (n+2)(n+4) and the unit-edge step divides by n+4. The second contributes n+2 directly. Both now have the same bare edge powers (0,2,4) and the same multiplier. This is an identity of expectations.

At variance one, collect integer multiplicities of factors n+e and cancel opposite multiplicities. For each index cross-multiply to compare the resulting expression coefficientwise against its original polynomial. The algorithm never selects a route by comparing polynomial values. The comparison uses the existing recurrence and structural key, with shared underlying theory.

`python3 -B research/formal/RI_LEAN_07_routes.py` under Python 3.12.16 returned

```json
{
  "bare_first_power": 729,
  "color_orbits": 690,
  "connected_pairs": 1050,
  "disconnected_pairs": 414,
  "extended_routes": 415,
  "first_disconnected": [
    [
      0,
      0,
      2,
      3,
      1,
      1
    ],
    [
      0,
      1,
      0,
      0,
      4,
      2
    ]
  ],
  "literal_components": 523,
  "nonzero": 3430,
  "stripping_steps_with_repetition": 16980,
  "structural_keys": 415
}
```

Every structural key had exactly one normalized expression and vice versa, with zero polynomial mismatches. The counts of stripping steps include repeated subproblems. Deriving the diagonal identity for all columns and transporting color symmetries in Lean remain separate obligations. The 415 classes describe this domain and equivalence relation. No minimal runtime, cost saving, or completed verification of a native BFSS consumer is claimed.
