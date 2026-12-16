import Lean

/-!
RI-LEAN-02: exact minimum cost of explaining a partial observation
under a declared cell-change budget. Two independent Boolean report
channels at a fixed equal input. Other cells are freely assignable.
Not a physical model, learned drift rate, or verified implementation.
-/
set_option autoImplicit false

namespace RICalibrationDrift

def cellCost (old : Option Bool) (current : Bool) : Nat :=
  match old with
  | none => 0
  | some b => if b = current then 0 else 1

def admissible (observed : Option Bool) (current : Bool) : Prop :=
  match observed with
  | none => True
  | some b => current = b

def minCost (old observed : Option Bool) : Nat :=
  match observed with
  | none => 0
  | some b => cellCost old b

def choose (old observed : Option Bool) : Bool :=
  match observed with
  | some b => b
  | none => old.getD false

theorem minCost_lower (old observed : Option Bool) (current : Bool)
    (h : admissible observed current) :
    minCost old observed ≤ cellCost old current := by
  cases observed with
  | none => simp [minCost]
  | some b =>
    change current = b at h
    subst current
    exact Nat.le_refl _

theorem choose_admissible (old observed : Option Bool) :
    admissible observed (choose old observed) := by
  cases observed <;> simp [admissible, choose]

theorem choose_cost (old observed : Option Bool) :
    cellCost old (choose old observed) = minCost old observed := by
  cases observed with
  | some b => rfl
  | none => cases old <;> simp [choose, minCost, cellCost]

def EqualPossible (a b ra rb : Option Bool) (d : Nat) : Prop :=
  ∃ x y : Bool, admissible ra x ∧ admissible rb y ∧
    cellCost a x + cellCost b y ≤ d

theorem equal_possible_iff (a b ra rb : Option Bool) (d : Nat) :
    EqualPossible a b ra rb d ↔ minCost a ra + minCost b rb ≤ d := by
  constructor
  · rintro ⟨x, y, hx, hy, hc⟩
    have h₁ := minCost_lower a ra x hx
    have h₂ := minCost_lower b rb y hy
    omega
  · intro h
    refine ⟨choose a ra, choose b rb, choose_admissible a ra,
      choose_admissible b rb, ?_⟩
    simpa only [choose_cost] using h

/-- Both equal-input cases must be ruled out to certify inequality. -/
theorem robust_certificate_iff (a0 b0 a1 b1 ra rb : Option Bool) (d : Nat) :
    (¬ EqualPossible a0 b0 ra rb d ∧ ¬ EqualPossible a1 b1 ra rb d) ↔
      (d < minCost a0 ra + minCost b0 rb ∧
       d < minCost a1 ra + minCost b1 rb) := by
  simp only [equal_possible_iff, Nat.not_le]

theorem minCost_le_one (old observed : Option Bool) :
    minCost old observed ≤ 1 := by
  cases observed with
  | none => simp [minCost]
  | some b =>
    cases old with
    | none => simp [minCost, cellCost]
    | some a =>
      by_cases h : a = b <;> simp [minCost, cellCost, h]

theorem two_changes_allow_equal (a b ra rb : Option Bool) :
    EqualPossible a b ra rb 2 := by
  apply (equal_possible_iff a b ra rb 2).2
  have h₁ := minCost_le_one a ra
  have h₂ := minCost_le_one b rb
  omega

/-- Old signatures 00 and 11, fresh report 01: one changed cell
suffices to explain the supposedly excluded equal input. -/
theorem one_change_counterexample :
    (¬ EqualPossible (some false) (some false) (some false) (some true) 0 ∧
     ¬ EqualPossible (some true) (some true) (some false) (some true) 0) ∧
     EqualPossible (some false) (some false) (some false) (some true) 1 := by
  simp [equal_possible_iff, minCost, cellCost]

#print axioms minCost_lower
#print axioms choose_admissible
#print axioms choose_cost
#print axioms equal_possible_iff
#print axioms robust_certificate_iff
#print axioms minCost_le_one
#print axioms two_changes_allow_equal
#print axioms one_change_counterexample

end RICalibrationDrift
