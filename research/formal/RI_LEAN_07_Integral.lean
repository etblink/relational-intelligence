import RI_LEAN_07_Donor

set_option autoImplicit false
noncomputable section
namespace RIIntegral
open MvPolynomial
open FCP.BFSSFixed52GaussianVolume FCP.BFSSFixed52WeightedMoments FCP.BFSSFixed52Stein

def G (a b : Color) : Poly := ∑ i : Fin 9, X (i, a) * X (i, b)

def E : Poly →+ ℝ where
  toFun := normalMoment
  map_zero' := by simp [normalMoment]
  map_add' := normalMoment_add

/-- Differentiate column zero along column c. -/
def D (c : Color) : Poly →+ Poly where
  toFun f := ∑ i : Fin 9, X (i,c) * pderiv (i, (0 : Color)) f
  map_zero' := by simp
  map_add' f g := by simp only [map_add, mul_add, Finset.sum_add_distrib]

lemma D_mul (c : Color) (f g : Poly) :
    D c (f * g) = D c f * g + f * D c g := by
  change (∑ i : Fin 9, X (i,c) * pderiv (i, (0 : Color)) (f*g)) =
    (∑ i : Fin 9, X (i,c) * pderiv (i, (0 : Color)) f) * g +
    f * (∑ i : Fin 9, X (i,c) * pderiv (i, (0 : Color)) g)
  rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [pderiv_mul]
  ring

lemma D_X (c a : Color) (s : Fin 9) :
    D c (X (s,a)) = if a = 0 then X (s,c) else 0 := by
  change (∑ i : Fin 9, X (i,c) * pderiv (i, (0 : Color)) (X (s,a) : Poly)) = _
  by_cases ha : a = 0
  · subst a
    rw [Finset.sum_eq_single s]
    · simp
    · intro i _ hi
      have h : (s,(0 : Color)) ≠ (i,(0 : Color)) := fun e => hi (congrArg Prod.fst e.symm)
      rw [pderiv_X_of_ne h, mul_zero]
    · simp
  · rw [ite_eq_right ha]
    apply Finset.sum_eq_zero
    intro i _
    have h : (s,a) ≠ (i,(0 : Color)) := fun e => ha (congrArg Prod.snd e)
    rw [pderiv_X_of_ne h, mul_zero]

lemma D_fixed (c a b : Color) (ha : a ≠ 0) (hb : b ≠ 0) :
    D c (G a b) = 0 := by
  unfold G
  rw [map_sum]
  apply Finset.sum_eq_zero
  intro i _
  rw [D_mul, D_X, D_X, ite_eq_right ha, ite_eq_right hb, zero_mul, mul_zero, add_zero]

lemma D_edge (c b : Color) (hb : b ≠ 0) : D c (G 0 b) = G c b := by
  unfold G
  rw [map_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [D_mul, D_X, D_X, ite_eq_left rfl, ite_eq_right hb, mul_zero, add_zero]

lemma D_norm (c : Color) : D c (G 0 0) = 2 * G 0 c := by
  unfold G
  rw [map_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [D_mul, D_X, ite_eq_left rfl]
  ring

lemma projected (c : Color) (hc : c ≠ 0) (f : Poly) :
    E (G 0 c * f) = 1 / 2 * E (D c f) := by
  unfold G
  change E ((∑ i : Fin 9, X (i, (0 : Color)) * X (i,c)) * f) =
    1 / 2 * E (∑ i : Fin 9, X (i,c) * pderiv (i, (0 : Color)) f)
  rw [Finset.sum_mul, map_sum, map_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [mul_assoc]
  have h : (i,c) ≠ (i,(0 : Color)) := fun e => hc (congrArg Prod.snd e)
  have hs := stein (i,0) (X (i,c) * f)
  rw [pderiv_mul, pderiv_X_of_ne h, zero_mul, zero_add] at hs
  exact hs

def Q := G 0 1 * G 2 2 - G 0 2 * G 1 2
def T (f : Poly) := G 2 2 * D 1 f - G 1 2 * D 2 f

theorem operator (f : Poly) : E (Q * f) = 1 / 2 * E (T f) := by
  unfold Q T
  rw [sub_mul, map_sub, mul_assoc, mul_assoc, projected 1 (by decide),
    projected 2 (by decide), D_mul, D_mul, D_fixed 1 2 2 (by decide) (by decide),
    D_fixed 2 1 2 (by decide) (by decide), zero_mul, zero_add, zero_add,
    map_sub, mul_sub]

lemma T_mul (f g : Poly) : T (f*g) = T f * g + f * T g := by
  unfold T
  rw [D_mul, D_mul]
  ring

lemma T_norm : T (G 0 0) = 2 * Q := by
  unfold T Q
  rw [D_norm, D_norm]
  ring

lemma T_pow {f : Poly} (h : T f = 0) (k : ℕ) : T (f^k) = 0 := by
  induction k with
  | zero =>
    rw [pow_zero]
    have h1 (c : Color) : D c 1 = 0 := by
      change (∑ i : Fin 9, X (i,c) * pderiv (i, (0 : Color)) (1 : Poly)) = 0
      simp only [pderiv_one, mul_zero, Finset.sum_const_zero]
    rw [T, h1, h1, mul_zero, mul_zero, sub_self]
  | succ k ih => rw [pow_succ, T_mul, ih, h, zero_mul, mul_zero, add_zero]

def rest (q r y z : ℕ) := G 1 1 ^ q * G 2 2 ^ r * G 0 2 ^ y * G 1 2 ^ z

lemma T_rest (q r y z : ℕ) : T (rest q r y z) = 0 := by
  have fixed (a b : Color) (ha : a ≠ 0) (hb : b ≠ 0) : T (G a b) = 0 := by
    simp only [T, D_fixed _ a b ha hb, mul_zero, sub_self]
  have edge : T (G 0 2) = 0 := by
    unfold T
    rw [D_edge 1 2 (by decide), D_edge 2 2 (by decide), mul_comm, sub_self]
  unfold rest
  simp only [T_mul, T_pow (fixed 1 1 (by decide) (by decide)),
    T_pow (fixed 2 2 (by decide) (by decide)), T_pow edge,
    T_pow (fixed 1 2 (by decide) (by decide)), zero_mul, mul_zero, add_zero]

lemma step {b : Poly} (hb : T b = 0) (p : ℕ) :
    T (G 0 0 ^ (p+1) * b) = (2 * (p+1) : ℕ) • (Q * (G 0 0 ^ p * b)) := by
  induction p with
  | zero =>
    rw [pow_zero, pow_one, T_mul, T_norm, hb, mul_zero, add_zero, one_mul, nsmul_eq_mul]
    push_cast
    ring
  | succ p ih =>
    rw [pow_succ' (G 0 0) (p+1), mul_assoc, T_mul, T_norm, ih, nsmul_eq_mul, nsmul_eq_mul]
    push_cast
    ring

theorem cancel_weighted {b : Poly} (hb : T b = 0) (p : ℕ) :
    E (Q * (G 0 0 ^ p * b)) = 0 := by
  induction p with
  | zero => rw [pow_zero, one_mul, operator, hb, map_zero, mul_zero]
  | succ p ih => rw [operator, step hb, map_nsmul, ih, smul_zero, mul_zero]

def mon (p q r i j k : ℕ) :=
  G 0 0 ^ p * G 1 1 ^ q * G 2 2 ^ r * G 0 1 ^ i * G 0 2 ^ j * G 1 2 ^ k

theorem transfer (p q r y z : ℕ) :
    normalMoment (mon p q (r+1) 1 y z) = normalMoment (mon p q r 0 (y+1) (z+1)) := by
  have h := cancel_weighted (T_rest q r y z) p
  have e : Q * (G 0 0 ^ p * rest q r y z) =
      mon p q (r+1) 1 y z - mon p q r 0 (y+1) (z+1) := by
    unfold Q rest mon
    ring
  rw [e, map_sub] at h
  exact sub_eq_zero.mp h

end RIIntegral
end

#print axioms RIIntegral.operator
#print axioms RIIntegral.cancel_weighted
#print axioms RIIntegral.transfer
