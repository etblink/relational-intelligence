# RI-LEAN-01 — Exact retained-evidence recurrence: R2 kernel-check receipt

2026-12-15 Pacific. **R2 STRICT_KERNEL_PASS — six roots.** L1. This is a scoped Lean kernel verification of an elementary mathematical contract, not F4 empirical qualification, an independent semantic audit of Python, or qualification of the entire LAP chain. The owner requested Lean verification rather than waiting for external mathematical review. Formalization and kernel checking can proceed without waiting for that review, but the exact mathematical statement, source binding, physical interpretation and behavioral claims have distinct evidence requirements.

## Exact evidence

- Source: [RI_LEAN_01_Retention.lean at tested commit](https://github.com/etblink/relational-intelligence/blob/2d53eb3a475cb6fdf19ca9d4ebe09d3d3d88545c/research/formal/RI_LEAN_01_Retention.lean), blob 3f74f8532433185011f36ca6f71c19cc0d79eb3f.
- Workflow blob 62a93dde76e31ecae9bf3a640f20859807e641a2; [R2 run 49622257082](https://github.com/etblink/relational-intelligence/actions/runs/49622257082), job 152820442580; push at exact tested commit 2d53eb3a475cb6fdf19ca9d4ebe09d3d3d88545c. Actual run and job completed success.
- Lean 4.34.1, x86_64 Linux, commit 5045d0056413266e57c625dcd7c365b10e377c52, official release archive SHA-256 recorded by runner 47bf4bbd78f70c2e9670598ab7124d92b6efb7330ff33e5fbb4030f6fd72e4e4. Same toolchain as pinned math donor; no Mathlib or BFSS import. Archive hash is observed, not separately authenticated by this review. GitHub-hosted public-repository CI; pinned checkout action, read-only contents, no paid compute requested, no LAB-0.
- Actual strict command: `lean -DwarningAsError=true research/formal/RI_LEAN_01_Retention.lean`. The audit requires all six named reports, no unexpected output and only the three standard axioms. Actual terminal marker: `RI_LEAN_01_STRICT_PASS: 6 roots`.

| Root | Actual axiom dependencies |
|---|---|
| extend_zero | propext, Classical.choice, Quot.sound |
| extend_one | propext, Classical.choice, Quot.sound |
| zeroFit_spec | propext, Classical.choice, Quot.sound |
| oneFit_spec | propext, Classical.choice, Quot.sound |
| withdrawal_monotone | propext, Quot.sound |
| no_summary_only_recovery | none |

No sorryAx or other unapproved axiom among the checked roots. GitHub runner's separate Node20 deprecation warning concerns the checkout action, not a Lean proof warning. [R1 run 49622114689](https://github.com/etblink/relational-intelligence/actions/runs/49622114689) at a89eaa9650b371695aa3e2b5a6935f7ef769f6ac failed because `prefix` is a reserved identifier. R2 renamed the binder to leftCost (and suffix to rightCost), with no mathematical change. Preserve R1 RED; do not reinterpret it as successful.

## Scope and correspondence

[Existing Aster decoder](../aster_context/infer.py) uses two masks, exact and near, over each unordered profile pair; its row costs are nonnegative minimum disagreement counts. The proof formalizes the per-pair predicate recurrence: prior cumulative cost plus row cost equals zero iff both zero; it is at most one iff prior at most one and row zero, or prior zero and row at most one. List induction establishes its equivalence to the total-cost bound; the cons recursion processes the tail first, but the sum characterization is order-independent. Lowering any one cost preserves feasibility. Cell removal weakly lowers minimum mismatch for a fixed pair, an elementary semantic link stated here, not a separate verified Python theorem. The counterexample compares histories of costs (1,0) and (0,1), identical two-flag summaries, then removes the first cost and introduces a fresh cost of one. These require different answers. The counterexample is per explanation, not a collision theorem for the full 136-pair bitset; no claim of globally optimal memory representation. [Aster retained evidence](../aster_retained/README.md) provides the separate actual Python census and literal oracle. The Lean roots do not certify implementation translation, the observed counts, the two-profile cap, the selection strategy's optimality, or autonomous acquisition.

## Next formalization priorities (not executed)

Use selective Lean, with the already pinned original mathematical donor (Lean 4.34.1; Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612, manifest 67d01d2717d0aaff59fb8814bb53581b961f42b4). Keep donor repo read-only until separately authorized changes. Begin with exact algebraic identities on the rank-three positive spectrum in LAP-8/9/10: potential and fixed-volume minimum with equality; pair-product response inversion and explicit lower-rank counterexamples. Recover and bind original boson and color-cross source declarations before claiming source-native qualification. Then prove the matrix identities, positive-power flow and gauge equivariance, and only afterward the L² lifting/measure-limit chain of LAP-11 and derivative countercontrol of LAP-12. Check what already exists in the donor first; avoid duplicate proofs or a whole new independent architecture. A scalar spectral proof alone is not the rank-three matrix theorem; a matrix proof alone is not the original quantum-carrier theorem. Pin and check named roots, reject sorryAx, preserve failure records and use independent consumers when justified. No new gate or blanket GREEN. F4 requires an authorized scientific adjudication for qualification, beyond a passing kernel check of the chosen statement. This receipt does not waive the AGAPE-9/RSR-30 access holds, FZ-PRECHECK or L2 boundary.