import RI_LEAN_04_LAPMatrix
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Tactic

set_option autoImplicit false
open Matrix RILAPMatrix
open scoped Matrix

namespace RILAPSupport

variable {n : Type*} [Fintype n]
abbrev Mat3 := Matrix (Fin 3) (Fin 3) ℝ
noncomputable def emb (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ) (A : Mat3) :
    Matrix n n ℝ := R*A*U

theorem emb_mul (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ)
    (h : U*R=1) (A B : Mat3) :
    emb R U A * emb R U B = emb R U (A*B) := by
  calc
    _ = R*(A*(U*R)*B)*U := by simp only [emb, Matrix.mul_assoc]
    _ = _ := by simp [h, emb]

theorem emb_trace (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ)
    (h : U*R=1) (A : Mat3) :
    (emb R U A).trace=A.trace := by
  rw [emb, Matrix.trace_mul_comm, ← Matrix.mul_assoc, h, Matrix.one_mul]

theorem emb_response (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ)
    (h : U*R=1) (A : Mat3) :
    response (emb R U A)=emb R U (response A) := by
  rw [response, emb_trace R U h, emb_mul R U h]
  unfold emb response
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul]

theorem compress_emb (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ)
    (h : U*R=1) (A : Mat3) :
    U * emb R U A * R = A := by
  calc
    _ = (U*R)*A*(U*R) := by simp only [emb, Matrix.mul_assoc]
    _ = _ := by simp [h]

theorem emb_injective (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ)
    (h : U*R=1) : Function.Injective (emb R U) := by
  intro A B he
  simpa only [compress_emb R U h] using congrArg (fun Z => U*Z*R) he

omit [Fintype n] in
theorem emb_one (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ) :
    emb R U 1=R*U := by simp [emb]

/-- The response has the same split projector, with explicit two-sided
relative inverse. No global inverse of the ambient singular matrix. -/
theorem relative_inverse (R : Matrix n (Fin 3) ℝ) (U : Matrix (Fin 3) n ℝ)
    (h : U*R=1) (A : Mat3) (ha : IsUnit A.det) :
    emb R U A * emb R U A⁻¹ = R*U ∧
    emb R U A⁻¹ * emb R U A = R*U := by
  rw [emb_mul R U h, emb_mul R U h, Matrix.mul_nonsing_inv _ ha,
    Matrix.nonsing_inv_mul _ ha, emb_one]
  exact ⟨rfl,rfl⟩

theorem same_projector (R Q : Matrix n (Fin 3) ℝ) (U W : Matrix (Fin 3) n ℝ)
    (h : U*R=1) (j : W*Q=1) (A B : Mat3)
    (ha : IsUnit A.det) (hb : IsUnit B.det)
    (he : emb R U A=emb Q W B) :
    R*U=Q*W := by
  obtain ⟨h1,h2⟩ := relative_inverse R U h A ha
  obtain ⟨j1,j2⟩ := relative_inverse Q W j B hb
  have hleft : (Q*W)*emb R U A = emb R U A := by
    rw [he, ← emb_one Q W, emb_mul Q W j, Matrix.one_mul]
  have hright : emb Q W B*(R*U) = emb Q W B := by
    rw [← he, ← emb_one R U, emb_mul R U h, Matrix.mul_one]
  calc
    R*U = (Q*W)*(R*U) := by rw [← h1, ← Matrix.mul_assoc, hleft]
    _ = Q*W := by rw [← j2, Matrix.mul_assoc, hright]

theorem split_response_injective (R Q : Matrix n (Fin 3) ℝ)
    (U W : Matrix (Fin 3) n ℝ) (h : U*R=1) (j : W*Q=1) (A B : Mat3)
    (ha : 0 < A.det) (hb : 0 < B.det)
    (ka : IsUnit (response A).det) (kb : IsUnit (response B).det)
    (he : response (emb R U A)=response (emb Q W B)) :
    emb R U A=emb Q W B := by
  have hp := same_projector R Q U W h j (response A) (response B) ka kb
    (by simpa only [emb_response R U h, emb_response Q W j] using he)
  let T : Mat3 := U*Q
  let S : Mat3 := W*R
  have hts : T*S=1 := by
    calc
      _ = U*(Q*W)*R := by simp only [T,S,Matrix.mul_assoc]
      _ = (U*R)*(U*R) := by rw [← hp]; simp only [Matrix.mul_assoc]
      _ = _ := by simp [h]
  have hst : S*T=1 := by
    calc
      _ = W*(R*U)*Q := by simp only [T,S,Matrix.mul_assoc]
      _ = (W*Q)*(W*Q) := by rw [hp]; simp only [Matrix.mul_assoc]
      _ = _ := by simp [j]
  have hd : (T*B*S).det=B.det := by
    have hh := congrArg Matrix.det hts
    rw [Matrix.det_mul, Matrix.det_one] at hh
    rw [Matrix.det_mul, Matrix.det_mul]
    calc
      T.det*B.det*S.det = (T.det*S.det)*B.det := by ring
      _ = _ := by rw [hh,one_mul]
  have hbemb : emb R U (T*B*S)=emb Q W B := by
    calc
      _ = (R*U)*(Q*B*W)*(R*U) := by simp only [emb,T,S,Matrix.mul_assoc]
      _ = (Q*(W*Q))*B*(W*Q)*W := by rw [hp]; simp only [Matrix.mul_assoc]
      _ = _ := by simp [j,emb]
  have hh : response A=response (T*B*S) := by
    apply emb_injective R U h
    rw [← emb_response R U h, ← emb_response R U h, hbemb]
    exact he
  rw [positive_det_response_injective A (T*B*S) ha (by rwa [hd]) hh, hbemb]

theorem positive_response_det (A : Mat3) (ha : A.PosDef) :
    IsUnit (response A).det := by
  classical
  let u := ha.1.eigenvectorUnitary
  let R : Mat3 := u
  let U : Mat3 := star R
  have hu : U*R=1 := Unitary.star_mul_self_of_mem u.property
  let d : Fin 3 → ℝ := ha.1.eigenvalues
  have he : A=emb R U (diagonal d) := by
    simpa [emb,R,U,d,u,Unitary.conjStarAlgAut_apply] using ha.1.spectral_theorem
  have hd : ∀ i, 0 < d i := ha.eigenvalues_pos
  have hdiag : response (diagonal d)=diagonal (fun i => d i*((∑ j, d j)-d i)) := by
    ext i j
    by_cases hij : i=j
    · subst j
      simp [response,Matrix.trace_diagonal,Matrix.diagonal_mul_diagonal,smul_eq_mul]
      ring
    · simp [response,Matrix.trace_diagonal,Matrix.diagonal_mul_diagonal,hij]
  have hpos : ∀ i, 0 < d i*((∑ j, d j)-d i) := by
    intro i
    apply mul_pos (hd i)
    rw [Fin.sum_univ_three]
    fin_cases i
    · change 0 < d 0 + d 1 + d 2 - d 0
      linarith [hd 1,hd 2]
    · change 0 < d 0 + d 1 + d 2 - d 1
      linarith [hd 0,hd 2]
    · change 0 < d 0 + d 1 + d 2 - d 2
      linarith [hd 0,hd 1]
  have hdet : IsUnit (response (diagonal d)).det := by
    rw [hdiag, Matrix.det_diagonal]
    exact isUnit_iff_ne_zero.mpr (ne_of_gt (Finset.prod_pos fun i _ => hpos i))
  rw [he,emb_response R U hu,emb,Matrix.det_mul,Matrix.det_mul]
  have hu' := congrArg Matrix.det hu
  rw [Matrix.det_mul,Matrix.det_one] at hu'
  have hR : IsUnit R.det := isUnit_iff_ne_zero.mpr (by
    intro hz
    rw [hz,mul_zero] at hu'
    norm_num at hu')
  have hU : IsUnit U.det := isUnit_iff_ne_zero.mpr (by
    intro hz
    rw [hz,zero_mul] at hu'
    norm_num at hu')
  exact (hR.mul hdet).mul hU

theorem gram_split (X : Matrix (Fin 3) n ℝ) (h : IsUnit (X*Xᵀ).det) :
    X*(Xᵀ*(X*Xᵀ)⁻¹)=1 ∧ emb (Xᵀ*(X*Xᵀ)⁻¹) X (X*Xᵀ)=Xᵀ*X := by
  constructor
  · rw [← Matrix.mul_assoc,Matrix.mul_nonsing_inv _ h]
  · unfold emb
    rw [Matrix.mul_assoc Xᵀ,Matrix.nonsing_inv_mul _ h,Matrix.mul_one]

theorem ambient_gram_injective (X Y : Matrix (Fin 3) n ℝ)
    (hx : (X*Xᵀ).PosDef) (hy : (Y*Yᵀ).PosDef)
    (h : response (Xᵀ*X)=response (Yᵀ*Y)) :
    Xᵀ*X=Yᵀ*Y := by
  obtain ⟨h1,h2⟩ := gram_split X (isUnit_iff_ne_zero.mpr (ne_of_gt hx.det_pos))
  obtain ⟨j1,j2⟩ := gram_split Y (isUnit_iff_ne_zero.mpr (ne_of_gt hy.det_pos))
  have he := split_response_injective _ _ X Y h1 j1 _ _
    hx.det_pos hy.det_pos (positive_response_det _ hx) (positive_response_det _ hy)
    (by rw [h2,j2]; exact h)
  rwa [h2,j2] at he

#print axioms emb_mul
#print axioms emb_trace
#print axioms emb_response
#print axioms compress_emb
#print axioms emb_injective
#print axioms emb_one
#print axioms relative_inverse
#print axioms same_projector
#print axioms split_response_injective
#print axioms positive_response_det
#print axioms gram_split
#print axioms ambient_gram_injective
end RILAPSupport
