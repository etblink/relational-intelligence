import Lean

/-!
RI-LEAN-01. Exact one-error evidence recurrence used by Aster.
This is a mathematical contract over per-pair nonnegative costs, not a
verified Python translation, physical realization, or LAB-0 execution.
-/

set_option autoImplicit false

namespace RIRetention

theorem extend_zero (prior row : Nat) :
    prior + row = 0 ↔ prior = 0 ∧ row = 0 := by
  omega

theorem extend_one (prior row : Nat) :
    prior + row ≤ 1 ↔
      (prior ≤ 1 ∧ row = 0) ∨ (prior = 0 ∧ row ≤ 1) := by
  omega

def zeroFit : List Nat → Prop
  | [] => True
  | c :: cs => zeroFit cs ∧ c = 0

def oneFit : List Nat → Prop
  | [] => True
  | c :: cs => (oneFit cs ∧ c = 0) ∨ (zeroFit cs ∧ c ≤ 1)

theorem zeroFit_spec (cs : List Nat) :
    zeroFit cs ↔ cs.sum = 0 := by
  induction cs with
  | nil => simp [zeroFit]
  | cons c cs ih =>
    simp only [zeroFit, ih, List.sum_cons]
    omega

theorem oneFit_spec (cs : List Nat) :
    oneFit cs ↔ cs.sum ≤ 1 := by
  induction cs with
  | nil => simp [oneFit]
  | cons c cs ih =>
    simp only [oneFit, ih, zeroFit_spec, List.sum_cons]
    omega

/-- Replacing a row's mismatch cost by a smaller one cannot exclude a
previously feasible explanation. A cell withdrawal has this property. -/
theorem withdrawal_monotone (leftCost rightCost oldCost newCost : Nat)
    (h : newCost ≤ oldCost)
    (fit : leftCost + oldCost + rightCost ≤ 1) :
    leftCost + newCost + rightCost ≤ 1 := by
  omega

def summary (a b : Nat) : Bool × Bool :=
  (decide (a + b = 0), decide (a + b ≤ 1))

def afterWithdrawalAndFreshRow (b : Nat) : Bool :=
  decide (b + 1 ≤ 1)

/-- The per-explanation pair of old exact/near flags alone cannot
recover every result after the first cost is withdrawn and a fresh
row of cost one arrives. This is not a collision theorem for the
full 136-explanation mask. -/
theorem no_summary_only_recovery :
    ¬ ∃ f : (Bool × Bool) → Bool, ∀ a b : Nat,
        f (summary a b) = afterWithdrawalAndFreshRow b := by
  intro h
  obtain ⟨f, hf⟩ := h
  have h₁ := hf 1 0
  have h₂ := hf 0 1
  change f (false, true) = true at h₁
  change f (false, true) = false at h₂
  rw [h₁] at h₂
  cases h₂

#print axioms extend_zero
#print axioms extend_one
#print axioms zeroFit_spec
#print axioms oneFit_spec
#print axioms withdrawal_monotone
#print axioms no_summary_only_recovery

end RIRetention
