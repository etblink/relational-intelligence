/-
RI QSD-T1 R1 — independently authored recipient bridge.
Donor: Sophontic Inc., Julian D. Michels, QSD 0.13.0,
97bbd423779f41859f4a05fd47658cad5cb86269, Lean files CC BY 4.0;
no patent license. This file imports the pinned donor, not vendored code.
Scope: finite admitted edge enumeration, pointwise Boolean representation;
not witness-rank recovery, finite stabilization, or LAB-0.
-/
import QSD.EpochI
import QSD.ExtensionCalculus
import QSD.EpochII
import QSD.Weave

set_option warningAsError true

namespace RI.QSDTransfer

abbrev Rule := QSD.EpochI.GroundRule

def encode {A E : Type} (edges : List E) (premises : E → List A)
    (target : E → A) : List (Rule A) :=
  edges.map fun e => ⟨premises e, target e⟩

/-- RI-side positive-rule semantics, independent of the donor Boolean evaluator.
    Edges are enumerated admitted instances, not inferred from reachability. -/
def step {A E : Type} (edges : List E) (premises : E → List A)
    (target : E → A) (P : A → Prop) (a : A) : Prop :=
  P a ∨ ∃ e ∈ edges, (∀ p ∈ premises e, P p) ∧ target e = a

def rounds {A E : Type} (edges : List E) (premises : E → List A)
    (target : E → A) : Nat → (A → Prop) → A → Prop
  | 0, P => P
  | k + 1, P => rounds edges premises target k (step edges premises target P)

private theorem all_iff {A : Type} (S : A → Bool) (xs : List A) :
    xs.all S = true ↔ ∀ x ∈ xs, S x = true := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.all_cons, Bool.and_eq_true, ih, List.mem_cons]
    constructor
    · rintro ⟨hx, hxs⟩ y (hy | hy)
      · subst y
        exact hx
      · exact hxs y hy
    · intro h
      exact ⟨h x (Or.inl rfl), fun y hy => h y (Or.inr hy)⟩

private theorem any_iff {A : Type} (S : A → Bool) (xs : List A) :
    xs.any S = true ↔ ∃ x ∈ xs, S x = true := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.any_cons, Bool.or_eq_true, ih, List.mem_cons]
    constructor
    · intro h
      cases h with
      | inl hx => exact ⟨x, Or.inl rfl, hx⟩
      | inr hxs =>
        obtain ⟨y, hy, hp⟩ := hxs
        exact ⟨y, Or.inr hy, hp⟩
    · rintro ⟨y, hy, hp⟩
      cases hy with
      | inl heq =>
        subst y
        exact Or.inl hp
      | inr hm => exact Or.inr ⟨y, hm, hp⟩

theorem one_step {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A)
    (S : A → Bool) (P : A → Prop) (h : ∀ a, S a = true ↔ P a)
    (a : A) :
    QSD.EpochI.applyRulesStep S (encode edges premises target) a = true ↔
      step edges premises target P a := by
  unfold QSD.EpochI.applyRulesStep step encode
  simp only [Bool.or_eq_true, any_iff, List.mem_map, Bool.and_eq_true,
    all_iff, decide_eq_true_eq, h]
  constructor
  · intro ht
    cases ht with
    | inl hp => exact Or.inl hp
    | inr hr =>
      obtain ⟨r, ⟨e, he, rfl⟩, hpre, htgt⟩ := hr
      exact Or.inr ⟨e, he, hpre, htgt⟩
  · intro ht
    cases ht with
    | inl hp => exact Or.inl hp
    | inr hr =>
      obtain ⟨e, he, hpre, htgt⟩ := hr
      exact Or.inr ⟨⟨premises e, target e⟩, ⟨e, he, rfl⟩, hpre, htgt⟩

theorem all_rounds {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (k : Nat)
    (S : A → Bool) (P : A → Prop) (h : ∀ a, S a = true ↔ P a)
    (a : A) :
    QSD.EpochI.iterRuleClosure k S (encode edges premises target) a = true ↔
      rounds edges premises target k P a := by
  induction k generalizing S P with
  | zero => exact h a
  | succ k ih =>
    change QSD.EpochI.iterRuleClosure k
      (QSD.EpochI.applyRulesStep S (encode edges premises target))
      (encode edges premises target) a = true ↔
      rounds edges premises target k (step edges premises target P) a
    exact ih _ _ (one_step edges premises target S P h)

theorem seed_persists {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (k : Nat)
    (S : A → Bool) (P : A → Prop) (h : ∀ a, S a = true ↔ P a)
    (a : A) (ha : P a) : rounds edges premises target k P a :=
  (all_rounds edges premises target k S P h a).mp
    (QSD.EpochI.iterRuleClosure_extensive k S (encode edges premises target) a
      ((h a).mpr ha))

/-- Negative control: the two published contrast predicates do not identify xor
    against every Boolean function. This rival is not in the named donor class. -/
def unseenCellRival (p : Bool × Bool) : Bool := p.1 && !p.2

theorem unseen_cell_counterexample :
    QSD.EpochI.obSupportContrast unseenCellRival = true ∧
    QSD.EpochI.obPolarityContrast unseenCellRival = true ∧
    unseenCellRival (false, true) ≠ QSD.EpochI.truePolSupport (false, true) := by
  decide

-- Small source-level controls, separate from the frozen LAB-0 manifest.
def fixturePremises (e : Nat) : List Bool := if e = 2 then [false] else []
def fixtureTarget (e : Nat) : Bool := decide (e = 2)
def fixtureRules : List (Rule Bool) := encode [0, 1, 2] fixturePremises fixtureTarget

theorem parallel_and_empty_premise_control :
    QSD.EpochI.iterRuleClosure 1 (fun _ => false) fixtureRules false = true ∧
    QSD.EpochI.iterRuleClosure 1 (fun _ => false) fixtureRules true = false ∧
    QSD.EpochI.iterRuleClosure 2 (fun _ => false) fixtureRules true = true := by
  decide

theorem unsupported_cycle_control :
    QSD.EpochI.iterRuleClosure 4 (fun _ : Bool => false)
      [⟨[true], true⟩] true = false := by
  decide

theorem no_admitted_rules_control :
    QSD.EpochI.iterRuleClosure 3 (fun _ : Bool => false) [] true = false := by
  decide

end RI.QSDTransfer

-- Fixed audit roots; this is not an audit of every exported declaration.
#print axioms QSD.EpochI.applyRulesStep_extensive
#print axioms QSD.EpochI.iterRuleClosure_monotone
#print axioms QSD.EpochI.iterRuleClosure_fixpoint_idempotent
#print axioms QSD.EpochI.groundDerives_iff_exists_depth
#print axioms QSD.EpochI.completenessRelativeToClass_iff_unseparated_nil
#print axioms QSD.EpochI.transfer_separation_witness
#print axioms QSD.ExtensionCalculus.categoryOfEdges_relation_invariant
#print axioms QSD.ExtensionCalculus.obstruction_persists
#print axioms QSD.ExtensionCalculus.Witnesses.conflict_total_obstructed
#print axioms QSD.EpochII.cgr_approximate_lumpability_linear_bound
#print axioms RI.QSDTransfer.one_step
#print axioms RI.QSDTransfer.all_rounds
#print axioms RI.QSDTransfer.seed_persists
#print axioms RI.QSDTransfer.unseen_cell_counterexample
#print axioms RI.QSDTransfer.parallel_and_empty_premise_control
#print axioms RI.QSDTransfer.unsupported_cycle_control
#print axioms RI.QSDTransfer.no_admitted_rules_control
#eval "QSD_T1_R1_CONSUMER_COMPLETE"
