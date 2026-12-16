import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic

set_option autoImplicit false
open Matrix
open scoped Matrix

namespace RILAPMatrix
variable {n m : Type*} [Fintype n] [Fintype m]

noncomputable def potential (C : Matrix n n ℝ) : ℝ :=
  (C.trace^2 - (C*C).trace)/2

noncomputable def response (C : Matrix n n ℝ) : Matrix n n ℝ :=
  C.trace • C - C*C

theorem response_trace (C : Matrix n n ℝ) :
    (response C).trace = 2*potential C := by
  simp only [response, potential, Matrix.trace_sub, Matrix.trace_smul, smul_eq_mul]
  ring

theorem outer_trace_square (w : n → ℝ) :
    (vecMulVec w w * vecMulVec w w).trace = (w ⬝ᵥ w)^2 := by
  rw [Matrix.vecMulVec_mul_vecMulVec, Matrix.vecMulVec_smul,
    Matrix.trace_smul, Matrix.trace_vecMulVec, smul_eq_mul]
  ring

theorem rank_one_update (C : Matrix n n ℝ) (w : n → ℝ) (a : ℝ) :
    potential (C + a • vecMulVec w w) - potential C =
      a*(C.trace*(w ⬝ᵥ w) - w ⬝ᵥ (C *ᵥ w)) := by
  have h : (C * vecMulVec w w).trace = w ⬝ᵥ (C *ᵥ w) := by
    rw [Matrix.mul_vecMulVec, Matrix.trace_vecMulVec, dotProduct_comm]
  have h' : (vecMulVec w w * C).trace = w ⬝ᵥ (C *ᵥ w) := by
    rw [Matrix.trace_mul_comm, h]
  simp only [potential, Matrix.trace_add, Matrix.trace_smul,
    Matrix.trace_vecMulVec, Matrix.add_mul, Matrix.mul_add,
    Matrix.smul_mul, Matrix.mul_smul, smul_eq_mul, h, h', outer_trace_square]
  ring

theorem gram_potential (X : Matrix m n ℝ) :
    potential (X*Xᵀ) = potential (Xᵀ*X) := by
  have h : ((X*Xᵀ)*(X*Xᵀ)).trace = ((Xᵀ*X)*(Xᵀ*X)).trace := by
    calc
      _ = (X * ((Xᵀ*X)*Xᵀ)).trace := by simp only [Matrix.mul_assoc]
      _ = (((Xᵀ*X)*Xᵀ)*X).trace := Matrix.trace_mul_comm _ _
      _ = _ := by simp only [Matrix.mul_assoc]
  unfold potential
  rw [h, Matrix.trace_mul_comm X Xᵀ]

omit [Fintype m] in
theorem gram_update [DecidableEq n] (X : Matrix m n ℝ) (L : Matrix n n ℝ)
    (v : n → ℝ) (a : ℝ) (h : L*Lᵀ = 1 + a • vecMulVec v v) :
    (X*L)*(X*L)ᵀ = X*Xᵀ + a • vecMulVec (X *ᵥ v) (X *ᵥ v) := by
  calc
    _ = (X*(L*Lᵀ))*Xᵀ := by simp only [Matrix.transpose_mul, Matrix.mul_assoc]
    _ = _ := by
      rw [h, Matrix.mul_add, Matrix.mul_one, Matrix.mul_smul, Matrix.add_mul,
        Matrix.smul_mul, Matrix.mul_vecMulVec, Matrix.vecMulVec_mul,
        Matrix.vecMul_transpose]

theorem spatial_response [DecidableEq n] (X : Matrix m n ℝ) (L : Matrix n n ℝ)
    (v : n → ℝ) (a : ℝ) (h : L*Lᵀ = 1 + a • vecMulVec v v) :
    potential ((X*L)*(X*L)ᵀ) - potential (X*Xᵀ) =
      a*(v ⬝ᵥ (response (Xᵀ*X) *ᵥ v)) := by
  rw [gram_update X L v a h, rank_one_update]
  have hnorm : (X *ᵥ v) ⬝ᵥ (X *ᵥ v) = v ⬝ᵥ ((Xᵀ*X) *ᵥ v) := by
    rw [← Matrix.mulVec_mulVec]
    exact (Matrix.dotProduct_transpose_mulVec X v (X *ᵥ v)).symm
  have hquad : (X *ᵥ v) ⬝ᵥ ((X*Xᵀ) *ᵥ (X *ᵥ v)) =
      v ⬝ᵥ (((Xᵀ*X)*(Xᵀ*X)) *ᵥ v) := by
    calc
      _ = (X *ᵥ v) ⬝ᵥ (X *ᵥ (Xᵀ *ᵥ (X *ᵥ v))) := by
        simp only [Matrix.mulVec_mulVec, Matrix.mul_assoc]
      _ = (Xᵀ *ᵥ (X *ᵥ v)) ⬝ᵥ (Xᵀ *ᵥ (X *ᵥ v)) := by
        rw [dotProduct_mulVec, ← Matrix.mulVec_transpose]
      _ = ((Xᵀ*X) *ᵥ v) ⬝ᵥ ((Xᵀ*X) *ᵥ v) := by rw [Matrix.mulVec_mulVec]
      _ = _ := by
        have ht : (Xᵀ*X)ᵀ = Xᵀ*X := by simp [Matrix.transpose_mul]
        have hh := Matrix.dotProduct_transpose_mulVec (Xᵀ*X) v ((Xᵀ*X) *ᵥ v)
        rw [ht] at hh
        simpa only [Matrix.mulVec_mulVec] using hh.symm
  rw [hnorm, hquad, Matrix.trace_mul_comm X Xᵀ]
  simp only [response, Matrix.sub_mulVec, Matrix.smul_mulVec, dotProduct_sub,
    dotProduct_smul, smul_eq_mul]

section Three
abbrev Mat3 := Matrix (Fin 3) (Fin 3) ℝ

noncomputable def complement (C : Mat3) : Mat3 :=
  potential C • (1 : Mat3) - response C

/-- The three-dimensional characteristic identity in the response variables. -/
theorem complement_mul (C : Mat3) :
    C * complement C = C.det • (1 : Mat3) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [complement, potential, response, Matrix.mul_apply, Matrix.trace_fin_three,
      Matrix.det_fin_three, Fin.sum_univ_succ, Matrix.one_apply, smul_eq_mul] <;> ring

theorem complement_det (C : Mat3) (h : 0 < C.det) :
    (complement C).det = C.det^2 := by
  have he := congrArg Matrix.det (complement_mul C)
  rw [Matrix.det_mul, Matrix.det_smul, Matrix.det_one, Fintype.card_fin] at he
  apply mul_left_cancel₀ (ne_of_gt h)
  nlinarith only [he]

theorem reconstruct_matrix (C : Mat3) (h : 0 < C.det) :
    C = C.det • (complement C)⁻¹ := by
  have hu : IsUnit (complement C).det := by
    rw [complement_det C h]
    exact isUnit_iff_ne_zero.mpr (pow_ne_zero 2 (ne_of_gt h))
  calc
    C = C * (complement C * (complement C)⁻¹) := by
      rw [Matrix.mul_nonsing_inv _ hu, Matrix.mul_one]
    _ = (C * complement C) * (complement C)⁻¹ := by rw [Matrix.mul_assoc]
    _ = _ := by rw [complement_mul, Matrix.smul_mul, Matrix.one_mul]

theorem positive_det_response_injective (C D : Mat3)
    (hc : 0 < C.det) (hd : 0 < D.det) (h : response C = response D) :
    C = D := by
  have hp : potential C = potential D := by
    have h1 := response_trace C
    rw [h, response_trace] at h1
    linarith
  have hm : complement C = complement D := by simp only [complement, hp, h]
  have hsq : C.det^2 = D.det^2 := by
    rw [← complement_det C hc, ← complement_det D hd, hm]
  have he : (C.det-D.det)*(C.det+D.det)=0 := by nlinarith only [hsq]
  have hdet : C.det = D.det := by
    rcases mul_eq_zero.mp he with hh | hh
    · linarith
    · linarith
  calc
    C = C.det • (complement C)⁻¹ := reconstruct_matrix C hc
    _ = D.det • (complement D)⁻¹ := by rw [hdet, hm]
    _ = D := (reconstruct_matrix D hd).symm

end Three

#print axioms response_trace
#print axioms outer_trace_square
#print axioms rank_one_update
#print axioms gram_potential
#print axioms gram_update
#print axioms spatial_response
#print axioms complement_mul
#print axioms complement_det
#print axioms reconstruct_matrix
#print axioms positive_det_response_injective
end RILAPMatrix
