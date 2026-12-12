/-
RI M1A: donor-free finite positive closure.
Formalizes P-CL in RI L1_PROOF_DOSSIER.md rev 0.3.
A is the already validated fact carrier; E is the edge-instance ID type.
The finite admission list is supplied externally. No JSON/schema validation,
provenance authentication, rank recovery, LAB-0 or model execution is claimed.
-/
import Std

set_option warningAsError true

namespace RI.NativeClosure

def step {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) (a : A) : Bool :=
  S a || edges.any (fun e => (premises e).all S && decide (target e = a))

def rounds {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) : Nat → A → Bool
  | 0 => S
  | k + 1 => step edges premises target (rounds edges premises target S k)

def Below {A : Type} (S T : A → Bool) : Prop :=
  ∀ a, S a = true → T a = true

def Closed {A E : Type} (edges : List E) (premises : E → List A)
    (target : E → A) (S : A → Bool) : Prop :=
  ∀ e ∈ edges, (∀ p ∈ premises e, S p = true) → S (target e) = true

theorem step_iff {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) (a : A) :
    step edges premises target S a = true ↔
      S a = true ∨ ∃ e ∈ edges, (∀ p ∈ premises e, S p = true) ∧ target e = a := by
  simp only [step, Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true,
    List.all_eq_true, decide_eq_true_eq]

theorem step_extensive {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) :
    Below S (step edges premises target S) := by
  intro a ha
  exact (step_iff edges premises target S a).mpr (Or.inl ha)

theorem step_monotone {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) {S T : A → Bool}
    (h : Below S T) :
    Below (step edges premises target S) (step edges premises target T) := by
  intro a ha
  apply (step_iff edges premises target T a).mpr
  rcases (step_iff edges premises target S a).mp ha with hs | ⟨e, he, hp, ht⟩
  · exact Or.inl (h a hs)
  · exact Or.inr ⟨e, he, fun p hm => h p (hp p hm), ht⟩

theorem fixed_iff_closed {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) :
    step edges premises target S = S ↔ Closed edges premises target S := by
  constructor
  · intro h e he hp
    have hfire := (step_iff edges premises target S (target e)).mpr
      (Or.inr ⟨e, he, hp, rfl⟩)
    rw [h] at hfire
    exact hfire
  · intro hc
    funext a
    cases hs : S a with
    | true => exact step_extensive edges premises target S a hs
    | false =>
      cases hstep : step edges premises target S a with
      | false => rfl
      | true =>
        rcases (step_iff edges premises target S a).mp hstep with ht | ⟨e, he, hp, htar⟩
        · rw [hs] at ht
          contradiction
        · have ht := hc e he hp
          rw [htar, hs] at ht
          contradiction

theorem rounds_below_closed {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S Q : A → Bool)
    (hS : Below S Q) (hQ : Closed edges premises target Q) :
    ∀ k, Below (rounds edges premises target S k) Q := by
  intro k
  induction k with
  | zero => exact hS
  | succ k ih =>
    have h := step_monotone edges premises target ih
    rw [(fixed_iff_closed edges premises target Q).mpr hQ] at h
    exact h

theorem seed_below_rounds {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) :
    ∀ k, Below S (rounds edges premises target S k) := by
  intro k
  induction k with
  | zero => intro a ha; exact ha
  | succ k ih =>
    intro a ha
    exact step_extensive edges premises target _ a (ih a ha)

-- Count not-yet-reached occurrences in a finite enumeration.
-- With a duplicate-free enumeration of all fact tokens this is n - s.
def missing {A : Type} (xs : List A) (S : A → Bool) : Nat :=
  match xs with
  | [] => 0
  | a :: rest => (if S a then 0 else 1) + missing rest S

def reached {A : Type} (xs : List A) (S : A → Bool) : Nat :=
  match xs with
  | [] => 0
  | a :: rest => (if S a then 1 else 0) + reached rest S

theorem missing_plus_reached {A : Type} (xs : List A) (S : A → Bool) :
    missing xs S + reached xs S = xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases hs : S a <;> simp [missing, reached, hs] <;> omega

theorem missing_mono {A : Type} (xs : List A) {S T : A → Bool}
    (h : Below S T) : missing xs T ≤ missing xs S := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons a xs ih =>
    cases hs : S a <;> cases ht : T a <;> simp [missing, hs, ht] at *
    · exact ih
    · omega
    · have hbad := h a hs
      rw [ht] at hbad
      contradiction
    · exact ih

theorem missing_strict {A : Type} (xs : List A) {S T : A → Bool}
    (h : Below S T) (a : A) (ha : a ∈ xs) (hs : S a = false)
    (ht : T a = true) : missing xs T < missing xs S := by
  induction xs with
  | nil => simp at ha
  | cons b xs ih =>
    rw [List.mem_cons] at ha
    rcases ha with heq | hm
    · subst b
      have hle := missing_mono xs h
      simp [missing, hs, ht]
      omega
    · have hlt := ih hm
      cases hbS : S b <;> cases hbT : T b <;> simp [missing, hbS, hbT] at *
      · exact hlt
      · omega
      · have hbad := h b hbS
        rw [hbT] at hbad
        contradiction
      · exact hlt

-- Abstract finite inflationary iteration. Monotonicity is not needed for
-- termination; deterministic equality at any stage persists.
def iterate {A : Type} (f : (A → Bool) → A → Bool)
    (S : A → Bool) : Nat → A → Bool
  | 0 => S
  | k + 1 => iterate f (f S) k

theorem iterate_succ_outer {A : Type} (f : (A → Bool) → A → Bool) :
    ∀ (k : Nat) (S : A → Bool), iterate f S (k+1) = f (iterate f S k) := by
  intro k
  induction k with
  | zero => intro S; rfl
  | succ k ih =>
    intro S
    show iterate f (f S) (k+1) = f (iterate f S (k+1))
    rw [ih (f S)]
    rfl

theorem iterate_fixed {A : Type} (f : (A → Bool) → A → Bool)
    (S : A → Bool) (h : f S = S) :
    ∀ k, iterate f S k = S := by
  intro k
  induction k with
  | zero => rfl
  | succ k ih => rw [iterate_succ_outer, ih, h]

theorem different_has_growth {A : Type} {S T : A → Bool}
    (h : Below S T) (hne : S ≠ T) :
    ∃ a, S a = false ∧ T a = true := by
  classical
  apply Classical.byContradiction
  intro hn
  apply hne
  funext a
  cases hs : S a <;> cases ht : T a
  · rfl
  · exact False.elim (hn ⟨a, hs, ht⟩)
  · have hb := h a hs
    rw [ht] at hb
    contradiction
  · rfl

theorem stabilize_by_missing {A : Type} (xs : List A) (hcover : ∀ a, a ∈ xs)
    (f : (A → Bool) → A → Bool) (hf : ∀ S, Below S (f S)) :
    ∀ (k : Nat) (S : A → Bool), missing xs S ≤ k →
      f (iterate f S k) = iterate f S k := by
  intro k
  induction k with
  | zero =>
    intro S hbound
    classical
    by_cases hfix : f S = S
    · exact hfix
    · obtain ⟨a, hs, ht⟩ := different_has_growth (hf S) (Ne.symm hfix)
      have hlt := missing_strict xs (hf S) a (hcover a) hs ht
      omega
  | succ k ih =>
    intro S hbound
    classical
    by_cases hfix : f S = S
    · rw [iterate_fixed f S hfix (k+1), hfix]
    · obtain ⟨a, hs, ht⟩ := different_has_growth (hf S) (Ne.symm hfix)
      have hlt := missing_strict xs (hf S) a (hcover a) hs ht
      have hnext : missing xs (f S) ≤ k := by omega
      exact ih (f S) hnext

theorem rounds_eq_iterate {A E : Type} [DecidableEq A] (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) :
    ∀ k, rounds edges premises target S k =
      iterate (step edges premises target) S k := by
  intro k
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [rounds, iterate_succ_outer, ih]

theorem stabilization {A E : Type} [DecidableEq A] (xs : List A)
    (hcover : ∀ a, a ∈ xs) (edges : List E) (premises : E → List A)
    (target : E → A) (S : A → Bool) :
    step edges premises target (rounds edges premises target S (xs.length - reached xs S)) =
      rounds edges premises target S (xs.length - reached xs S) := by
  rw [rounds_eq_iterate]
  apply stabilize_by_missing xs hcover (step edges premises target)
    (step_extensive edges premises target)
  have hcount := missing_plus_reached xs S
  omega

def closure {A E : Type} [DecidableEq A] (xs : List A) (edges : List E)
    (premises : E → List A) (target : E → A) (S : A → Bool) : A → Bool :=
  rounds edges premises target S (xs.length - reached xs S)

theorem closure_least {A E : Type} [DecidableEq A] (xs : List A)
    (hcover : ∀ a, a ∈ xs) (edges : List E) (premises : E → List A)
    (target : E → A) (S : A → Bool) :
    Below S (closure xs edges premises target S) ∧
    Closed edges premises target (closure xs edges premises target S) ∧
    ∀ Q : A → Bool, Below S Q → Closed edges premises target Q →
      Below (closure xs edges premises target S) Q := by
  refine ⟨seed_below_rounds edges premises target S _, ?_, ?_⟩
  · exact (fixed_iff_closed edges premises target _).mp
      (stabilization xs hcover edges premises target S)
  · intro Q hS hQ
    exact rounds_below_closed edges premises target S Q hS hQ _

theorem closure_intersection {A E : Type} [DecidableEq A] (xs : List A)
    (hcover : ∀ a, a ∈ xs) (edges : List E) (premises : E → List A)
    (target : E → A) (S : A → Bool) (a : A) :
    closure xs edges premises target S a = true ↔
      ∀ Q : A → Bool, Below S Q → Closed edges premises target Q → Q a = true := by
  have hc := closure_least xs hcover edges premises target S
  constructor
  · intro ha Q hS hQ
    exact hc.2.2 Q hS hQ a ha
  · intro h
    exact h _ hc.1 hc.2.1

theorem closure_idempotent {A E : Type} [DecidableEq A] (xs : List A)
    (hcover : ∀ a, a ∈ xs) (edges : List E) (premises : E → List A)
    (target : E → A) (S : A → Bool) :
    closure xs edges premises target (closure xs edges premises target S) =
      closure xs edges premises target S := by
  have hc := closure_least xs hcover edges premises target S
  unfold closure at ⊢
  rw [rounds_eq_iterate]
  apply iterate_fixed
  exact (fixed_iff_closed edges premises target _).mpr hc.2.1

-- Concrete negative control: one round need not be idempotent.
def chainPremises (e : Bool) : List (Fin 3) := if e then [1] else [0]
def chainTarget (e : Bool) : Fin 3 := if e then 2 else 1
def chainSeed (a : Fin 3) : Bool := decide (a = 0)

theorem fixed_round_not_idempotent :
    rounds [false,true] chainPremises chainTarget chainSeed 1 2 = false ∧
    rounds [false,true] chainPremises chainTarget
      (rounds [false,true] chainPremises chainTarget chainSeed 1) 1 2 = true := by
  decide

theorem empty_carrier_control :
    closure ([] : List Empty) ([] : List Empty)
      (fun e => nomatch e) (fun e => nomatch e) (fun a => nomatch a) =
      (fun a => nomatch a) := by
  funext a
  exact nomatch a

end RI.NativeClosure
