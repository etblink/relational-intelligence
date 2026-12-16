# RI incremental coverage — revision under domain expansion

2026-12-15 Pacific. L1 analytical / exact local rational replay / not Lean-qualified. Continues [RI witness sufficiency](RI_WITNESS_SUFFICIENCY.md), F5-P3, F2 and LAP-12. No architecture, model execution, physical BFSS claim, donor changes, LAB-0 or gate change.

## Scope and exact update criterion

Let old observations be the m-by-n matrix M and a target row t. The expanded model has additional coordinates w in R^k; the same m observations are now [M C] and the target is [t z]. This assumes the old domain embeds as w=0, exact linear responses, and known C and z. Retain an echelon row basis with row provenance, a complete basis L for the left kernel of M, and prior target reductions. For old sufficient targets choose a row a with aM=t. Every other solution is a+bL. Consequently

    [t z] is in row([M C]) iff z-aC is in row(LC).

Proof: (a+bL)M=t since LM=0; its new component equals aC+bLC. Conversely any expanded representation restricted to old columns represents t and differs from a by a left-kernel row, expressible via L. This is an exact extension certificate. The old row dependencies can acquire nonzero response to new coordinates; discarding them prematurely can destroy the ability to repair a certificate without rebuilding.

Four outcomes:
- Retained: z=aC; old certificate works unchanged.
- Repaired: residual z-aC is nonzero but in row(LC); obtain b and update the certificate to a+bL.
- Invalidated: residual is outside row(LC). Choose w in ker(LC) with (z-aC)w nonzero. Since L spans the left kernel, Cw is in col(M), so solve Mu=-Cw by old echelon back-substitution. Then [M C](u,w)=0 and [t z](u,w)=(z-aC)w nonzero.
- Old defect: if Mv=0 and tv nonzero, (v,0) remains a defect of the expanded model. No new information from mere domain expansion makes the old target sufficient.

The outcome retained vs repaired depends on the selected old certificate. Sufficiency itself does not. A complete left-kernel basis is needed for the converse; an arbitrary subset can falsely invalidate. A change to existing columns, withdrawal of a measurement, nonlinear domain, or a new target on the old coordinates requires separate treatment. Raw row provenance and domain assumptions are retained.

## Exact local verification

Executed Python 3 twice in local container, using Fraction rational arithmetic and deterministic seed 20261215. Local replay file ri_incremental_coverage_check.py, git blob hash d4b1fc4e0ab80806736e570e01ad825c80fbdbe9. Attempt to upload this source file through the repository connector was blocked; no repository replay URL or successful upload is asserted. Source is available as a local conversation artifact. This record preserves analytical derivation, controls, observed counts and scope.

Four explicit controls (one each): retained, repaired, invalidated, old defect. Example M=[[1,0],[1,0]], C=[[0,0],[1,0]]. Target t=[1,0] with z=[0,0] retains the first-row certificate; z=[1,0] repairs via the redundant second row; z=[0,1] is invalidated. t=[0,1] with z=[0,0] remains unresolved.

120 deterministic synthetic cases, old dimension 12, expanded dimension 15, 18 observation rows, old rank 8, 12 targets per case. New columns drawn from small integers with 0 through 3 potentially active new dimensions. Compared incremental classification with a freshly built full echelon basis and verified both algorithms' explicit success coefficients or kernel-defect vectors against original expanded matrices. Same-author, shared reduction routine; not independent verification. All 1440 comparisons and certificates pass (plus four explicit controls).

Observed output:
- retained 450
- repaired 360
- invalidated 270
- old_defect 360
- initial old basis and target reduction vector eliminations 18443
- incremental new correction basis and target reduction vector eliminations 2513
- full rebuild and target reduction vector eliminations 21494

The last two counts compare nonzero elimination updates after a previously established cache; the old preparation is charged separately. About 88.31% fewer counted vector eliminations in the synthetic update workloads. Counts omit matrix products, back-substitution, verification, cache storage, scalar operation cost, coefficient bit complexity, and timing. The vectors also have different widths. This is NOT an 88% runtime improvement, memory advantage, or general complexity theorem; cases are constructed not representative of empirical intelligence workloads. Counting the initial cache setup too gives 20956 counted eliminations vs 21494 for fresh rebuild, before omitted costs. This study tests one extension per cached problem, not long-run amortization.

## RI significance and next boundary

The result distinguishes preservation of a conclusion from preservation of its original derivation. Redundancy may provide latent correction capacity. A recipient can retain the old result with its scope, replace its justification where valid, or publish an explicit newly unresolved direction. No extrapolation to autonomous cognition. Domain expansion alone cannot establish the actual hidden state. Cost-aware relevance must decide which certificates to revise first.

Next minimal question: under withdrawal or replacement of an available observation, can we preserve exactly those justified distinctions that have alternate support while promptly invalidating conclusions whose support disappeared? Test an incremental deletion criterion with explicit redundant and indispensable observations, then compare with full recomputation and account for actual computational costs. Consolidate before expanding further.

## Repository replay restored — 2026-12-15 Pacific

The repository upload limitation described above was historical. The owner supplied the unchanged [replay source](ri_incremental_coverage_check.py) through [PR #111](https://github.com/etblink/relational-intelligence/pull/111), initial head 37d6d73554b4d2f207ada0571f0a41f11aa02101. Project Lead checked the changed-file list and fetched the source at that immutable head; the Git blob SHA is exactly d4b1fc4e0ab80806736e570e01ad825c80fbdbe9, matching the original recorded and previously replayed file. No new experiment or qualification claimed. The previous blocked-upload record is retained; source availability is restored upon integration of this PR.
