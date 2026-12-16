import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic

set_option autoImplicit false

namespace RICoverage

variable {K : Type*} [Field K]
variable {V W Z B : Type*}
variable [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W]
variable [AddCommGroup Z] [Module K Z]
variable [AddCommGroup B] [Module K B]

/-- State-side target-relative sufficiency. -/
def Determines (M : V →ₗ[K] W) (T : V →ₗ[K] Z) : Prop :=
  ∀ x y, M x = M y → T x = T y

theorem determines_iff_ker (M : V →ₗ[K] W) (T : V →ₗ[K] Z) :
    Determines M T ↔ LinearMap.ker M ≤ LinearMap.ker T := by
  constructor
  · intro h v hv
    have h0 : M v = M 0 := by rw [map_zero]; exact LinearMap.mem_ker.mp hv
    exact LinearMap.mem_ker.mpr (by simpa only [map_zero] using h v 0 h0)
  · intro h x y hxy
    have hv : x-y ∈ LinearMap.ker M := LinearMap.mem_ker.mpr (by rw [map_sub, hxy, sub_self])
    exact sub_eq_zero.mp (by simpa only [map_sub] using LinearMap.mem_ker.mp (h hv))

/-- The factor is defined on the range, then extended to the whole observation space. -/
theorem factorization_iff (M : V →ₗ[K] W) (T : V →ₗ[K] Z) :
    LinearMap.ker M ≤ LinearMap.ker T ↔ ∃ A : W →ₗ[K] Z, A.comp M = T := by
  constructor
  · intro h
    let g := ((LinearMap.ker M).liftQ T h).comp M.quotKerEquivRange.symm.toLinearMap
    obtain ⟨A, hA⟩ := LinearMap.exists_extend g
    refine ⟨A, ?_⟩
    ext x
    let u : LinearMap.range M := ⟨M x, LinearMap.mem_range.mpr ⟨x,rfl⟩⟩
    have he := congrArg (fun f : LinearMap.range M →ₗ[K] Z => f u) hA
    change A (M x) = T x
    change A (M x) = g u at he
    rw [he]
    change ((LinearMap.ker M).liftQ T h) (M.quotKerEquivRange.symm u) = T x
    rw [show M.quotKerEquivRange.symm u = (LinearMap.ker M).mkQ x from
      M.quotKerEquivRange_symm_apply_image x u.property]
    exact Submodule.liftQ_apply _ _ x
  · rintro ⟨A,hA⟩ v hv
    apply LinearMap.mem_ker.mpr
    rw [← hA, LinearMap.comp_apply, LinearMap.mem_ker.mp hv, map_zero]

theorem defect_iff (M : V →ₗ[K] W) (T : V →ₗ[K] Z) :
    ¬ Determines M T ↔ ∃ v, M v = 0 ∧ T v ≠ 0 := by
  classical
  rw [determines_iff_ker]
  constructor
  · intro h
    by_contra hn
    apply h
    intro v hv
    apply LinearMap.mem_ker.mpr
    by_contra ht
    exact hn ⟨v, LinearMap.mem_ker.mp hv, ht⟩
  · rintro ⟨v,hv,ht⟩ h
    exact ht (LinearMap.mem_ker.mp (h (LinearMap.mem_ker.mpr hv)))

/-- Coefficient-side convention: M maps coefficients to witness combinations,
and L parameterizes the entire kernel, not just some known dependencies. -/
def Complete (M : V →ₗ[K] W) (L : B →ₗ[K] V) : Prop :=
  ∀ v, M v = 0 ↔ ∃ b, L b = v

theorem certificate_fiber (M : V →ₗ[K] W) (L : B →ₗ[K] V)
    (hL : Complete M L) (a c : V) (t : W) (ha : M a = t) :
    M c = t ↔ ∃ b, c = a + L b := by
  constructor
  · intro hc
    obtain ⟨b,hb⟩ := (hL (c-a)).mp (by rw [map_sub,hc,ha,sub_self])
    refine ⟨b,?_⟩
    rw [hb]
    abel
  · rintro ⟨b,rfl⟩
    have hz := (hL (L b)).mpr ⟨b,rfl⟩
    rw [map_add,ha,hz,add_zero]

theorem expansion_iff (M : V →ₗ[K] W) (L : B →ₗ[K] V)
    (C : V →ₗ[K] Z) (hL : Complete M L) (a : V) (t : W) (z : Z)
    (ha : M a = t) :
    (∃ c, M c = t ∧ C c = z) ↔ z-C a ∈ LinearMap.range (C.comp L) := by
  constructor
  · rintro ⟨c,hc,hz⟩
    obtain ⟨b,hb⟩ := (certificate_fiber M L hL a c t ha).mp hc
    have hs : C a + C (L b) = z := by rw [← map_add,← hb,hz]
    refine LinearMap.mem_range.mpr ⟨b,?_⟩
    change C (L b) = z-C a
    calc
      _ = C a + C (L b) - C a := by abel
      _ = _ := by rw [hs]
  · intro h
    obtain ⟨b,hb⟩ := LinearMap.mem_range.mp h
    change C (L b) = z-C a at hb
    refine ⟨a+L b,(certificate_fiber M L hL a (a+L b) t ha).mpr ⟨b,rfl⟩,?_⟩
    rw [map_add,hb]
    abel

theorem withdrawal_iff (M : V →ₗ[K] W) (L : B →ₗ[K] V)
    (P : V →ₗ[K] Z) (hL : Complete M L) (a : V) (t : W) (ha : M a = t) :
    (∃ c, M c = t ∧ P c = 0) ↔ P a ∈ LinearMap.range (P.comp L) := by
  constructor
  · rintro ⟨c,hc,hp⟩
    obtain ⟨b,hb⟩ := (certificate_fiber M L hL a c t ha).mp hc
    have hs : P a + P (L b) = 0 := by rw [← map_add,← hb,hp]
    refine LinearMap.mem_range.mpr ⟨-b,?_⟩
    change P (L (-b)) = P a
    calc
      _ = -(P (L b)) := by simp
      _ = P a - (P a + P (L b)) := by abel
      _ = _ := by rw [hs,sub_zero]
  · intro h
    obtain ⟨b,hb⟩ := LinearMap.mem_range.mp h
    change P (L b) = P a at hb
    have hz := (hL (L b)).mpr ⟨b,rfl⟩
    refine ⟨a-L b,?_,?_⟩
    · rw [map_sub,ha,hz,sub_zero]
    · rw [map_sub,hb,sub_self]

/-- Old model is included as new coordinates equal zero. -/
theorem expansion_old_defect (M : V →ₗ[K] W) (T : V →ₗ[K] Z)
    (M' : (V × B) →ₗ[K] W) (T' : (V × B) →ₗ[K] Z)
    (hM : ∀ v, M' (v,0) = M v) (hT : ∀ v, T' (v,0) = T v)
    (v : V) (hv : M v = 0) (ht : T v ≠ 0) :
    M' (v,0) = 0 ∧ T' (v,0) ≠ 0 := by
  rw [hM,hT]
  exact ⟨hv,ht⟩

theorem withdrawal_old_defect (M : V →ₗ[K] W) (T : V →ₗ[K] Z)
    (P : W →ₗ[K] B) (v : V) (hv : M v = 0) (ht : T v ≠ 0) :
    (P.comp M) v = 0 ∧ T v ≠ 0 := by
  exact ⟨by simp [hv],ht⟩

/-- Rank loss for deleting coordinates on the coefficient side.
P is surjective (as is the restriction to a subset of coordinates). -/
theorem withdrawal_rank_loss [FiniteDimensional K V]
    (M : V →ₗ[K] W) (L : B →ₗ[K] V) (P : V →ₗ[K] Z)
    (hL : Complete M L) (hP : Function.Surjective P) :
    Module.finrank K (LinearMap.range M) -
      Module.finrank K (LinearMap.range (M.comp (LinearMap.ker P).subtype)) =
      Module.finrank K Z - Module.finrank K (LinearMap.range (P.comp L)) := by
  let A := M.comp (LinearMap.ker P).subtype
  let D := P.comp (LinearMap.ker M).subtype
  let e : LinearMap.ker A ≃ₗ[K] LinearMap.ker D :=
    { toFun := fun x => ⟨⟨x.val.val, LinearMap.mem_ker.mpr (LinearMap.mem_ker.mp x.property)⟩,
          LinearMap.mem_ker.mpr (LinearMap.mem_ker.mp x.val.property)⟩
      invFun := fun x => ⟨⟨x.val.val, LinearMap.mem_ker.mpr (LinearMap.mem_ker.mp x.property)⟩,
          LinearMap.mem_ker.mpr (LinearMap.mem_ker.mp x.val.property)⟩
      left_inv := fun x => by apply Subtype.ext; apply Subtype.ext; rfl
      right_inv := fun x => by apply Subtype.ext; apply Subtype.ext; rfl
      map_add' := by intro x y; apply Subtype.ext; apply Subtype.ext; rfl
      map_smul' := by intro r x; apply Subtype.ext; apply Subtype.ext; rfl }
  have he := e.finrank_eq
  have hr : LinearMap.range D = LinearMap.range (P.comp L) := by
    ext y
    constructor
    · intro hy
      obtain ⟨x,hx⟩ := LinearMap.mem_range.mp hy
      obtain ⟨b,hb⟩ := (hL x.val).mp (LinearMap.mem_ker.mp x.property)
      refine LinearMap.mem_range.mpr ⟨b,?_⟩
      change P (L b) = y
      rw [hb]
      exact hx
    · intro hy
      obtain ⟨b,hb⟩ := LinearMap.mem_range.mp hy
      exact LinearMap.mem_range.mpr
        ⟨⟨L b, LinearMap.mem_ker.mpr ((hL (L b)).mpr ⟨b,rfl⟩)⟩,hb⟩
  have hM := LinearMap.finrank_range_add_finrank_ker M
  have hA := LinearMap.finrank_range_add_finrank_ker A
  have hD := LinearMap.finrank_range_add_finrank_ker D
  have hi : Function.Injective (LinearMap.range P).subtype := by
    intro x y h
    apply Subtype.ext
    exact h
  have hs : Function.Surjective (LinearMap.range P).subtype := by
    intro z
    obtain ⟨v,hv⟩ := hP z
    exact ⟨⟨P v, LinearMap.mem_range.mpr ⟨v,rfl⟩⟩,hv⟩
  have hrange : Module.finrank K (LinearMap.range P) = Module.finrank K Z :=
    (LinearEquiv.ofBijective (LinearMap.range P).subtype ⟨hi,hs⟩).finrank_eq
  have hp : Module.finrank K Z + Module.finrank K (LinearMap.ker P) = Module.finrank K V := by
    have h := LinearMap.finrank_range_add_finrank_ker P
    rw [hrange] at h
    exact h
  change Module.finrank K (LinearMap.range M) - Module.finrank K (LinearMap.range A) =
    Module.finrank K Z - Module.finrank K (LinearMap.range (P.comp L))
  rw [← hr]
  omega

theorem joint_withdrawal_control :
    let I : ℚ →ₗ[ℚ] ℚ := LinearMap.id
    let dup := I.prod I
    Determines ((LinearMap.fst ℚ ℚ ℚ).comp dup) I ∧
    Determines ((LinearMap.snd ℚ ℚ ℚ).comp dup) I ∧
    ¬ Determines (0 : ℚ →ₗ[ℚ] ℚ) I := by
  dsimp only
  refine ⟨?_,?_,?_⟩
  · intro x y h
    exact h
  · intro x y h
    exact h
  · intro h
    exact zero_ne_one (h 0 1 (by simp))

#print axioms determines_iff_ker
#print axioms factorization_iff
#print axioms defect_iff
#print axioms certificate_fiber
#print axioms expansion_iff
#print axioms withdrawal_iff
#print axioms expansion_old_defect
#print axioms withdrawal_old_defect
#print axioms withdrawal_rank_loss
#print axioms joint_withdrawal_control

end RICoverage
