# RI-LEAN-04 — R3 strict matrix response kernel pass

2026-12-15 Pacific. **R3 STRICT_KERNEL_PASS — ten roots.** [Run 49688075307](https://github.com/etblink/relational-intelligence/actions/runs/49688075307), job 153054422589, completed success, exact tested commit 685bc34eab5c88e25b6a5ed8cd299c5d507344a9. [Plan](RI_LEAN_04_PLAN.md), [source correspondence and failure history](RI_LEAN_04_SOURCE_BINDING.md).

- [Tested Lean source](https://github.com/etblink/relational-intelligence/blob/685bc34eab5c88e25b6a5ed8cd299c5d507344a9/research/formal/RI_LEAN_04_LAPMatrix.lean), blob 7e911ef070329425ef7ead12caaeff4983e28bd5.
- [Tested workflow](https://github.com/etblink/relational-intelligence/blob/685bc34eab5c88e25b6a5ed8cd299c5d507344a9/.github/workflows/ri-lean-lap-matrix-04.yml), blob a16656a8cf623a66c54b751a1859d7c505404b46.
- Lean 4.34.1 x86_64 release, commit 5045d0056413266e57c625dcd7c365b10e377c52; archive digest verified against existing observed pin. Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612 verified. Minimal temporary Lake project, cache preparation succeeded. Not a full independent environment rebuild.
- All ten named reports exactly [propext, Classical.choice, Quot.sound]. No sorryAx or foreign axioms. Strict warning-as-error proof and report parser passed. Actual marker RI_LEAN_04_STRICT_PASS: 10 roots.

| Root | Statement |
|---|---|
| response_trace | tr K = 2V for finite real square matrices |
| outer_trace_square | tr((wwᵀ)^2)=(wᵀw)^2 |
| rank_one_update | V(C+a wwᵀ)-V(C)=a(tr C · wᵀw−wᵀCw) |
| gram_potential | V(XXᵀ)=V(XᵀX) for rectangular X |
| gram_update | Given LLᵀ=I+a vvᵀ, (XL)(XL)ᵀ=XXᵀ+a(Xv)(Xv)ᵀ |
| spatial_response | Under that hypothesis, potential difference exactly a vᵀK(XᵀX)v |
| complement_mul | For 3×3 C, C(V(C)I−K(C))=det(C)I |
| complement_det | For det C>0, det(V(C)I−K(C))=(det C)^2 |
| reconstruct_matrix | For det C>0, C=det(C)·(V(C)I−K(C))⁻¹ |
| positive_det_response_injective | For positive-determinant real 3×3 C,D, K(C)=K(D) implies C=D |

R1 #49687279202 RED (unused section instance plus two vector-product rewrites); R2 #49687801849 RED (remaining associativity goal). Nine roots reported standard axioms in each; spatial_response had sorryAx owing to failed elaboration. R3 corrects associativity explicitly, no substantive theorem changes. Preserve both failed runs. No new empirical qualification.

The exact finite-matrix identities verify the LAP-10 polynomial response conditional on the stated strain law and the potential definition. On 3×3 matrices, the inverse uses the positive determinant recovered as the positive square root of the complement determinant (the square-root rewriting is mathematical interpretation, not an additional named root). Neither spectral basis selection nor symmetry of the 3×3 input is required. The original 9×9 rank-three Gram support/compression proof remains open; the matrix result cannot be applied to a singular 9×9 matrix as if it were invertible. See source binding for source-native potential-root qualification gap, rank-two collision, orientation/gauge and physical-access limits. RI-LEAN-03 was not imported as a dependency; the new independent algebraic route strengthens its scalar result. No separate independent semantic review, no full scientific GREEN, no source-native acquisition law, no H dynamics, donor modification, LAB-0, or new gate.

Next: prove recoverability of the rank-three support from K and transport the 3×3 inverse along a common orthonormal identification. The pinned Mathlib Spectrum.lean (73e60598b11ac26f4de08f94ed25cb6fd0eb00e6) provides spectral_theorem, eigenvectorUnitary, rank_eq_card_non_zero_eigs and trace_eq_sum_eigenvalues; Analysis/Matrix/PosDef.lean (5ed87a4e89156114c838a1c80a17bee923db0a8d) provides eigenvalues_nonneg; Matrix/Rank.lean (31faae9f47694f8f386f96f3529dfb84a0d6fb2a) provides rank_transpose_mul_self and ker_mulVecLin_transpose_mul_self. These are inspected proof resources, not already established target roots. Preserve explicit premises, avoid additional architecture or infrastructure. L1 stays open.