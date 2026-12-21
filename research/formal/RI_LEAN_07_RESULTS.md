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
