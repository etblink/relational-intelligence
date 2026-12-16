# RI-LEAN-05 — R2 strict ambient Gram reconstruction

2026-12-15 Pacific. **R2 STRICT_KERNEL_PASS — 12 named roots.** [Run 49691716486](https://github.com/etblink/relational-intelligence/actions/runs/49691716486), job 153066838624, completed success at b2d6a8bed20bbd1daf165f655c06775c360da197. [Prospective plan](RI_LEAN_05_PLAN.md). L1. Exact tested source [RI_LEAN_05_LAPSupport.lean](https://github.com/etblink/relational-intelligence/blob/b2d6a8bed20bbd1daf165f655c06775c360da197/research/formal/RI_LEAN_05_LAPSupport.lean) blob dcf11ab4a75af704ce880383df03180234ec7a28; workflow blob d9a01a42d3b9ac21faa6abbe60673c8371067237. Prior [RI-LEAN-04](RI_LEAN_04_RECEIPT.md) source blob 7e911ef070329425ef7ead12caaeff4983e28bd5 checked in runner and compiled as imported module, not copied statements. Lean 4.34.1 commit 5045d0056413266e57c625dcd7c365b10e377c52, pinned Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612, previously observed archive digest verified; not a complete independent environment audit. All twelve exact root reports only propext, Classical.choice, Quot.sound. Strict warning-as-error check and marker RI_LEAN_05_STRICT_PASS: 12 roots, actual logs read. No sorryAx or unapproved axioms.

## Verified roots

| Root | Scope |
|---|---|
| emb_mul | R A U embedding preserves multiplication if U R=I |
| emb_trace | Same embedding preserves trace |
| emb_response | Same embedding intertwines response K |
| compress_emb | U emb(A) R=A |
| emb_injective | Embedding injective |
| emb_one | Embedded identity is R U |
| relative_inverse | If det A is a unit, embedded A and A⁻¹ multiply in both orders to R U |
| same_projector | Equal embeddings of invertible matrices force equal split projectors |
| split_response_injective | Two split representations with positive core determinants and invertible core responses are equal if their ambient responses agree |
| positive_response_det | For positive definite real 3×3 A, det K(A) is a unit; uses exact Hermitian spectral theorem and strictly positive eigenvalues |
| gram_split | Given invertible color Gram C=XXᵀ, U=X, R=XᵀC⁻¹ satisfy U R=I and R C U=XᵀX |
| ambient_gram_injective | For X,Y real 3×n with positive definite color Grams, K(XᵀX)=K(YᵀY) implies XᵀX=YᵀY |

## Actual mathematical mapping

No choice of orthonormal support basis is needed. For X with C=XXᵀ positive definite and G=XᵀX, the split maps R=XᵀC⁻¹, U=X give G=R C U. Response(C) is invertible by the proved spectral lemma. Both G and K(G) have image im R=im Xᵀ and kernel ker U: inclusion follows by factorization, reverse image inclusion from multiplying by R A⁻¹ for the relevant core A=C or K(C); kernel follows by applying U and invertibility of A. These are elementary consequences of the checked split identities, not separately named Lean range/kernel roots. In the Gram case P=R U is the orthogonal projector onto the row span (C symmetric, its inverse symmetric, and P²=P). The verified same_projector root shows its uniqueness given K even for abstract split representations without symmetry. The two representations can be related by T=U Q, S=W R where W Q=I and Q W=R U. T S=S T=I. Re-embed T B S in the first frame; its determinant equals det B. The imported RI-LEAN-04 positive_det_response_injective then finishes the proof. For full row rank 3, C is positive definite because vᵀC v=||Xᵀv||²>0 for v≠0, an elementary standard equivalence not a separately checked source root here. Thus n=9 under that hypothesis is covered by the actual theorem; no singular 9×9 inverse invoked.

Exact prior [LAP-10](../agape/LAP_10_COUNTERFACTUAL_WITNESS.md) potential/response definitions, E08-IBI source pins and separate scalar-potential root receipt gap remain as in RI-LEAN-03/04. The new proof completes the abstract ambient Gram injectivity portion, not original physical potential binding, actual strain access, joint signed-triple gauge orbit classification, optimal probe count, continuous evolution, or source-native cognitive access. Rank-two counterexample in RI-LEAN-03 remains. Positive determinant alone is not a sufficient premise for invertible response of indefinite matrices; explicit positive definiteness is used for Gram cores. No claim of information reconstruction across arbitrary domains.

## Failure history

R1 [49691132859](https://github.com/etblink/relational-intelligence/actions/runs/49691132859), tested 725dd0808c7c5cf74263b979043ea7b95159e267, job 153064833291, completed failure. Unused section instance warning in emb_one, relative_inverse left a conjunction of reflexive equalities, unqualified Unitary.conjStarAlgAut_apply identifier, Fin 3 sum normalization not sufficient for linarith, unused simp argument. Seven roots had standard axioms only; relative_inverse, same_projector, split_response_injective, positive_response_det and ambient_gram_injective reported sorryAx from failed proof/dependencies. R2 closes the conjunction, qualifies namespace, makes Fin 3 sum and literal indices explicit, removes unused instance/argument; unchanged substantive theorem statements. R1 remains RED.

Same-author semantic review and separate kernel verification; no independent scientific qualification. No donor changes, LAB-0, gate change, or new architecture. Separate [BFSS witness scrambling study](../quantum_information/BFSS_WITNESS_SCRAMBLING.md) is analytical and coefficient-checked, not qualified by this Lean run. Next: target exact polarization/signed-incidence completion where useful and investigate actual Hamiltonian transport of admissible observable families using original source scope; do not conflate constructed algebraic evolution with BFSS black-hole dynamics.