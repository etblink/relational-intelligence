# RI-LEAN-06 — R3 strict adaptive witness coverage

2026-12-15 Pacific. **R3 STRICT_KERNEL_PASS — 10 primary named theorem roots + 2 compiled consumers.** [Run 49714491211](https://github.com/etblink/relational-intelligence/actions/runs/49714491211), job 153142810087, completed success at 46f8717a50653bc91fc41327b416e1597d0ec2a5. [Prospective plan and R1/R2 failure records](RI_LEAN_06_PLAN.md).

Exact tested [primary source](https://github.com/etblink/relational-intelligence/blob/46f8717a50653bc91fc41327b416e1597d0ec2a5/research/formal/RI_LEAN_06_Coverage.lean) blob 677142573a2757c882487cd3535f641e7e72bdf8; compiled consumer blob c513d3b690f5924c2cae0086b22a4d7ef0acd212; workflow blob 9500de39e071090268209fe5370cdd20e8823e23. Lean 4.34.1 commit 5045d0056413266e57c625dcd7c365b10e377c52, archive digest verified by workflow, Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612 checked by workflow. 8908 cache files decompressed; not a fresh source build of all dependencies. Warning-as-error primary compilation, separate consumer importing compiled .olean, and exact root-set axiom audit succeeded. Actual job logs inspected: all twelve reports contain only propext, Classical.choice, Quot.sound or subsets (expansion_old_defect and withdrawal_old_defect omit Classical.choice). No sorryAx, no forbidden axioms. Actual emitted marker: RI_LEAN_06_STRICT_PASS: 10 roots + 2 consumers.

## Verified roots and scope

| Root | Mathematical claim |
|---|---|
| determines_iff_ker | For linear maps on a vector space over a field, target equality on every observation fiber iff observation kernel is contained in target kernel. |
| factorization_iff | Under the same full-vector-space hypotheses, kernel inclusion iff a linear factor exists on the entire observation codomain, by extension from its range. |
| defect_iff | Failure of determination iff a vector annihilated by observations has a nonzero target. |
| certificate_fiber | Given M(a)=t and Complete(M,L), every certificate for t is exactly a+L(b) for some b. |
| expansion_iff | Given an old certificate, joint M(c)=t and C(c)=z attainable iff z-C(a) lies in range(C∘L). |
| withdrawal_iff | Given an old certificate, M(c)=t and P(c)=0 attainable iff P(a) lies in range(P∘L). |
| expansion_old_defect | Old defect survives extension when both expanded maps restrict to old maps on (v,0). |
| withdrawal_old_defect | Old defect survives postcomposition of the state-side observation map. |
| withdrawal_rank_loss | With finite-dimensional coefficient space V, surjective P and Complete(M,L), rank(M)-rank(M restricted to ker P)=dim(Z)-rank(P∘L), with ranks as natural-number finranks. |
| joint_withdrawal_control | Duplicate rational scalar observations individually sufficient but zero observations insufficient. |
| expansion_consumer | Separate imported use for rational coefficient space Fin 3→ℚ and target space Fin 2→ℚ. |
| withdrawal_consumer | Separate imported use in the same rational specialization. |

Complete(M,L) means for every v, M(v)=0 iff there exists b with L(b)=v. It requires exact kernel coverage but not an independent parameter basis. Coefficient-side M maps witness coefficients to their linear combination, transposed relative to the state-side observation convention; no implicit identification of the two spaces. Coordinate deletion P selects removed coefficients, ker P is the zero-extension of surviving coefficients. Finite-dimensional proof explicitly equates the two restricted kernels and uses rank-nullity plus bijective range inclusion for P. The natural-number difference represents rank loss because a restriction cannot increase rank and rank(P∘L)≤dim(Z). These inequalities are standard consequences, not separately named verified roots.

## Same-author semantic review and disposition

Reviewed exact tested primary source and plan, plus the compiled consumer and workflow blob pins; compared R3 proof repair scope to R1/R2 records. No theorem assumptions weakened. The two consumers use the generic results in a concrete rational type but still take completeness and observation maps as hypotheses; they do not certify a concrete computed matrix, elimination implementation or full physics model. Factorization is a mathematical existence theorem, not a constructive algorithm or a bound on precision. Domain expansion and withdrawal are exact linear identities, not claims of epistemic truth outside a stipulated model. For incomplete L, the necessity direction may fail; full kernel coverage is explicit. Rank loss requires finite dimension and surjective coordinate selection. No result implies actual access to quantum observables or retention under arbitrary nonlinear interventions.

Separate related analytical records: [hierarchy](../quantum_information/BFSS_WITNESS_HIERARCHY.md), [sufficiency](../quantum_information/RI_WITNESS_SUFFICIENCY.md), [incremental expansion](../quantum_information/RI_INCREMENTAL_COVERAGE.md), [withdrawal](../quantum_information/RI_WITNESS_WITHDRAWAL.md), [repeated-update handoff](../quantum_information/RI_REPEATED_COVERAGE_PLAN.md). They remain analytical/local replay evidence, not qualified by this kernel check. The expansion replay upload remains unavailable; the local file hash d4b1fc4e0ab80806736e570e01ad825c80fbdbe9 was independently re-read by git hash-object in this turn and Python replay reproduced 1440/1440 comparisons, four explicit controls, all four decision totals and elimination counts. No separate human/external semantic review; same-author semantic review plus independent kernel verification only. No scientific GREEN_QUALIFIED adjudication of the wider RI research. L1 provisional integration appropriate under F4; preserve R1/R2 RED dispositions and exact revision pins.

## Next boundary

57 cumulative primary RI roots from prior 47 + 10; the two consumer roots are tracked separately, not counted in that sum. No new model, architecture, donor change, LAB-0, gate change, actual deletion or physical BFSS claim. Next: specify and test dynamic dependency and solving-basis maintenance with a fair full-recomputation baseline; account for initialization, maintenance, memory, fallback and certificate validation. Prospective handoff not executed, no performance claims beyond recorded one-update synthetic checks.

## Replay availability follow-up — 2026-12-15 Pacific

The expansion replay upload limitation recorded at R3 receipt time was resolved by owner upload through [PR #111](https://github.com/etblink/relational-intelligence/pull/111). [Restored replay](../quantum_information/ri_incremental_coverage_check.py), blob d4b1fc4e0ab80806736e570e01ad825c80fbdbe9, verified exactly against the historical hash. This is a source-availability correction, not a new execution or change to RI-LEAN-06 qualification scope. The original receipt and failure history remain intact.
