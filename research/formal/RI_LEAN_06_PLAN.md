# RI-LEAN-06 — adaptive witness certificates (prospective R1 plan)

2026-12-15 Pacific. L1; owner authorized consolidation and targeted Lean formalization. Same branch and PR #110, no new experimental gate, model, architecture or donor changes. This plan precedes workflow dispatch. Prior RI-LEAN-05 receipt retains its separate Gram-domain qualification.

Use linear maps over a field (including the original real/rational finite matrix setting). On the state side, M and T are observation and target maps. On the coefficient side M sends observation coefficients to a linear combination of the witness rows, L parameterizes precisely its kernel, C is the map of new coordinate contributions, P is restriction to withdrawn coefficient indices. This deliberate transpose of the state-side convention is documented to prevent conflating observation and certificate spaces.

Named R1 roots:
- determines_iff_ker: equality of observations implies equality of targets iff kernel inclusion.
- factorization_iff: kernel inclusion iff the target factors through the observation by a linear map (full vector spaces).
- defect_iff: failure of determination iff a nonzero target on an observation-kernel vector exists.
- certificate_fiber: all coefficients representing the same target differ by a relation in the complete kernel.
- expansion_iff: new component z is attainable exactly when z-C a is in range(C.comp L).
- withdrawal_iff: target is attainable using coefficients zero on withdrawn indices iff P a is in range(P.comp L).
- expansion_old_defect: an old kernel defect remains a defect on the embedded old domain.
- withdrawal_old_defect: a former observation-kernel defect survives any postcomposition of observations.
- withdrawal_rank_loss: for finite-dimensional coefficient space V, surjective deletion-coordinate projection P and complete kernel parameterization L, rank M minus rank of M restricted to ker P equals dim(deleted coefficient space) minus rank(P.comp L).
- joint_withdrawal_control: scalar duplicate witnesses have individually sufficient retained observations but jointly insufficient zero observations.

Use exact pinned Lean 4.34.1 archive digest and Mathlib commit already used by RI-LEAN-05, strict warnings as errors, no admitted proofs. Audit all ten named theorem roots; allow only propext, Classical.choice, Quot.sound, and require exact pass sentinel. Compile source and a separate consumer importing the compiled module with two root uses (expansion/withdrawal); audit both consumer roots under same whitelist. A candidate run or ordinary workflow success is not a receipt; require exact head, completed successful strict check and actual logs. Preserve any failures and don't weaken theorem statements to force a pass. Scientific GREEN_QUALIFIED still requires applicable independent evaluation/adjudication under F4.

Prior local replay re-executed in this turn: expansion 1440/1440 plus four controls, withdrawal 1440/1440 plus seven controls and 120 rank-loss identities; exact original blob hashes match d4b1fc4e0ab80806736e570e01ad825c80fbdbe9 and 5bbcf34bc4e8785e784f3561dbf5fcc47f927628. Expansion source remains local because its upload was blocked previously; do not claim full repository replay availability. Timing differs across runs; no repeated-update cost claim.

Scope: generic formal identities, not a verified implementation of elimination, quantum measurement, full BFSS dynamics, autonomous cognition or empirical efficiency. Same-author semantic review and independent kernel check are separate. Consolidation and future repeated-update cost study only after evidence review; no new model execution.


## R1 failure disposition and R2 repair plan

[Run 49712461932](https://github.com/etblink/relational-intelligence/actions/runs/49712461932), job 153136047635, exact tested commit ae2155d27312057e786518af91946a136ff01492, candidate source blob d7c288dafde636e39e3afe7773aefa810a31dd39. Completed failure after successful pinned toolchain and Mathlib preparation. Actual logs inspected. Nine named roots reported only the three approved axioms (or subsets); withdrawal_rank_loss reported sorryAx from the elaboration error at line 179. No compiled consumer or strict sentinel reached. Preserve R1 RED, not scientific disproof.

The sole diagnostic is a type mismatch: simp [htop] did not transport finrank of P.range to finrank of Z in rank-nullity for the surjective projection. R2 will use explicit rewriting of the range equality followed by Submodule.finrank_top. All ten theorem statements, consumer source, hypotheses, strict warning policy, imports and axiom whitelist remain unchanged. If further errors appear, retain them before repair. No claim of R2 success until actual log audit.


## R2 failure disposition and R3 repair plan

[Run 49713322114](https://github.com/etblink/relational-intelligence/actions/runs/49713322114), job 153138899783, tested e741c416c0199b8dfd366c536dc1acc1711ca48f, source blob 53dde8a7a7d47295e10516b51d4c21713ab29472. Completed failure; actual logs read. Toolchain and pinned Mathlib passed. The sole proof diagnostic is line 180: unknown constant Submodule.finrank_top. Nine roots have only approved axioms; withdrawal_rank_loss reports sorryAx, compiled consumers not reached. R2 remains RED; no mathematical counterexample inferred.

R3 avoids the unavailable identifier and dependent rewriting of submodule top. Use the inclusion of range P into Z as an explicitly bijective linear map: injective by Subtype.ext, surjective by the given hP (choose v with P v=z and use the range element P v). Apply LinearEquiv.ofBijective and its finrank_eq, already used in the same proof for the two kernel subtypes. Transport the rank-nullity identity with this explicit finrank equality. Ten theorem statements, assumptions, imports, two consumers and workflow acceptance conditions unchanged. Await actual strict logs for R3.
