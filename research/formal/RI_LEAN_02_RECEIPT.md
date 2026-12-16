# RI-LEAN-02 — Calibration drift: strict kernel-check receipt

2026-12-15 Pacific. **R1 STRICT_KERNEL_PASS — eight roots.** [Run #49679240990](https://github.com/etblink/relational-intelligence/actions/runs/49679240990), job 153023776825, exact tested revision 952000e2dda6ed9611a960dd761cd8fba9131779. Push-triggered branch proof workflow, all steps completed successfully. Checked logs confirm archive digest, Lean 4.34.1 (commit 5045d0056413266e57c625dcd7c365b10e377c52), warningAsError, eight exact axiom reports and terminal marker RI_LEAN_02_STRICT_PASS: 8 roots. Prior RI-LEAN-01 observed toolchain archive SHA-256 47bf4bbd78f70c2e9670598ab7124d92b6efb7330ff33e5fbb4030f6fd72e4e4 was enforced, not newly independently authenticated. Checkout action pin 11bd71901bbe5b1630ceea73d27597364c9af683. Runner reports separate Node20 deprecation warning, not Lean proof warning.

- [Exact Lean source](https://github.com/etblink/relational-intelligence/blob/952000e2dda6ed9611a960dd761cd8fba9131779/research/formal/RI_LEAN_02_CalibrationDrift.lean), blob 230d4b78e814c64f2f03b059de86d6731af2942a.
- [Exact workflow](https://github.com/etblink/relational-intelligence/blob/952000e2dda6ed9611a960dd761cd8fba9131779/.github/workflows/ri-lean-calibration-drift-02.yml), blob 8a8fbbbe6a7ed78335d8c46ba04feab8faee4468.

| Root | Actual axioms |
|---|---|
| minCost_lower | propext |
| choose_admissible | propext |
| choose_cost | propext |
| equal_possible_iff | propext, Quot.sound |
| robust_certificate_iff | propext, Quot.sound |
| minCost_le_one | propext, Quot.sound |
| two_changes_allow_equal | propext, Quot.sound |
| one_change_counterexample | propext, Quot.sound |

No sorryAx, no unapproved axioms. The source proves necessity and constructive attainment of the minimum mismatch count for two independent Boolean report cells, exact feasibility under a Nat budget, and the conjunction of two equal-case exclusions; at budget 2 no equal case can be excluded. The coordinate report counterexample verifies that one changed cell suffices for an equal-world explanation of report 01, despite the old stable certificate. The mathematical contract is independent of Mathlib and imports Lean only. The extension to the full calibrated truth tables in [calibration drift](../calibration_drift/README.md) uses the explicitly declared independence/free-assignment premise for the other cells. It is not a verified JS translation, not a new proof of the qualified donor SCC3A/SCC3B0 sources, and not a formal proof of the source root identity or full joint-law permutation argument. These latter specializations are preserved with their exact donor roots and analytical proofs. No new F4 scientific qualification, autonomy, drift probability, source-native access, physical realization, or gate transition. Same-context formalization and separate kernel/axiom check; no independent semantic review. No LAB-0 or donor changes.
