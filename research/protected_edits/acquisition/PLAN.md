# RWSP-02 | Prospective test of observation cost

18 December 2026 Pacific. L1 exploratory calculation under [#28](https://github.com/etblink/relational-intelligence/issues/28). [RWSP-01](../README.md) is integrated at f659667e4eb48f72c41f3e8d8b50781fb783ec5a. Reuse the two ordered directions in [its coefficient test](../witness.json) and [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md). Challenge the transfer of the [cheapest representative per accessible span](../../quantum_information/RI_TARGET_DIRECTED_RESULTS.md) to a different objective.

Can we find the least expensive additional readings for a fixed linear change of (0,1) on (X,Y) when readout size and worst-case output error are both limited? Exact protection holds for nominal features. Allow bounded additive errors on readings, with all signs possible. A single coefficient vector must meet both limits. Prices and errors are synthetic. No acquisition or intervention on a model or physical system.

## Frozen design

P is always available. Each menu adds two distinct options from A through F. Take any subset of that pair. Each acquisition costs its listed amount once. Inputs below are coefficients of the two archived probes, which have unit normalized responses on their respective directions after division by three.

| ID | X | Y | cost | error radius |
| --- | ---: | ---: | ---: | ---: |
| P | 1 | 1 | 0 | 1/20 |
| A | 1 | 0 | 1 | 1/20 |
| B | 0 | 1 | 4 | 1/100 |
| C | 0 | 1/4 | 2 | 1/100 |
| D | -1 | 1 | 3 | 1/20 |
| E | 0 | 1 | 1 | 1/5 |
| F | 2 | 1 | 2 | 1/100 |

Cross 15 menus with error tolerances 1/100, 1/50, 3/100, 1/20, 1/10, 1/5 and squared Euclidean norm caps 1/2, 3/4, 1, 2, 16. Choose minimum total price, then fewer additions, then alphabetical ID. Report infeasibility explicitly. Compare the cheapest nominal choice checked against both caps, the best feasible single addition and an optimistic rule testing the two minima separately. Count ties at nominal minimum price separately from strict cost increases.

## Predictions and checks

Expect same-span failure, a need for complementary purchases, and cases in which the two separate optima give a false positive. The A,B menu motivated the design. Use exact rationals. Compare minimum squared norm under each error tolerance via support/sign enumeration and an independent algebraic route using the one free parameter and interval clipping. Validate the selected coefficients on both directions and every noise corner. Check equality at caps, increasing-budget monotonicity, no-access failure, identical rows with different noise (B,E), scaling and a pair-only case. Fail affected claims for any discrepancy. Retain code, actual outputs, adverse findings and repairs. All methods share design and authorship.

Scope is a finite synthetic check and derivation. No new Lean qualification, model access, LAB-0, deployment, paid compute, donor edits or gate changes.
