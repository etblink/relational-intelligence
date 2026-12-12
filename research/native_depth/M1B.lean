/-
M1B: donor-free derivation depth and earliest rank.
Uses M1A's native synchronous operator; no QSD or Mathlib imports.
Source: L1_PROOF_DOSSIER rev 0.3 P-RANK and the reviewed QSD boundary.
A is an already validated fact carrier, R an externally admitted list of IDs.
No operational validation, provenance authentication or candidate execution.
-/
import M1A

set_option warningAsError true

namespace RI.NativeDepth
open RI.NativeClosure

section
variable {A E : Type} [DecidableEq A]
variable (R : List E) (U : E → List A) (v : E → A) (S : A → Bool)

/-- Inductive bounded derivability: seed height zero, rule height at most k+1,
    including empty-premise rules at height one. Persistence permits slack. -/
inductive DerivesAtMost (R : List E) (U : E → List A) (v : E → A)
    (S : A → Bool) : Nat → A → Prop where
  | seed {a : A} : S a = true → DerivesAtMost R U v S 0 a
  | persist {k : Nat} {a : A} : DerivesAtMost R U v S k a →
      DerivesAtMost R U v S (k+1) a
  | fire {k : Nat} {e : E} : e ∈ R →
      (∀ p ∈ U e, DerivesAtMost R U v S k p) →
      DerivesAtMost R U v S (k+1) (v e)

theorem rounds_iff_depth :
    ∀ k a, rounds R U v S k a = true ↔ DerivesAtMost R U v S k a := by
  intro k
  induction k with
  | zero =>
    intro a
    constructor
    · intro h
      exact .seed h
    · intro h
      cases h with
      | seed hs => exact hs
  | succ k ih =>
    intro a
    change step R U v (rounds R U v S k) a = true ↔ _
    rw [step_iff]
    constructor
    · rintro (h | ⟨e, he, hp, ht⟩)
      · exact .persist ((ih a).mp h)
      · rw [← ht]
        exact .fire he (fun p hm => (ih p).mp (hp p hm))
    · intro h
      cases h with
      | persist hd => exact Or.inl ((ih _).mpr hd)
      | fire he hp => exact Or.inr ⟨_, he, fun p hm => (ih p).mpr (hp p hm), rfl⟩

theorem rounds_monotone :
    ∀ (j k : Nat), j ≤ k → Below (rounds R U v S j) (rounds R U v S k) := by
  intro j k
  induction k generalizing j with
  | zero =>
    intro h a ha
    have hj : j = 0 := by omega
    subst j
    exact ha
  | succ k ih =>
    intro h a ha
    by_cases hEq : j = k+1
    · subst j
      exact ha
    · have hj : j ≤ k := by omega
      exact step_extensive R U v _ a (ih j hj a ha)

def FirstRank (k : Nat) (a : A) : Prop :=
  rounds R U v S k a = true ∧
    ∀ j, j < k → rounds R U v S j a = false

theorem rank_exists_bounded :
    ∀ k a, rounds R U v S k a = true →
      ∃ j, j ≤ k ∧ FirstRank R U v S j a := by
  intro k
  induction k with
  | zero =>
    intro a h
    refine ⟨0, Nat.le_refl _, h, ?_⟩
    intro j hj
    omega
  | succ k ih =>
    intro a h
    cases hp : rounds R U v S k a with
    | true =>
      obtain ⟨j, hj, hr⟩ := ih a hp
      exact ⟨j, by omega, hr⟩
    | false =>
      refine ⟨k+1, Nat.le_refl _, h, ?_⟩
      intro j hj
      cases hv : rounds R U v S j a with
      | false => rfl
      | true =>
        have ht := rounds_monotone R U v S j k (by omega) a hv
        rw [hp] at ht
        contradiction

theorem rank_unique {a : A} {j k : Nat}
    (hj : FirstRank R U v S j a) (hk : FirstRank R U v S k a) : j = k := by
  by_cases h : j < k
  · have hb := hk.2 j h
    rw [hj.1] at hb
    contradiction
  · by_cases h' : k < j
    · have hb := hj.2 k h'
      rw [hk.1] at hb
      contradiction
    · omega

theorem rank_zero (a : A) : FirstRank R U v S 0 a ↔ S a = true := by
  constructor
  · intro h
    exact h.1
  · intro h
    refine ⟨h, ?_⟩
    intro j hj
    omega

theorem rank_iff_min_depth (k : Nat) (a : A) :
    FirstRank R U v S k a ↔
      DerivesAtMost R U v S k a ∧
        ∀ j, j < k → ¬ DerivesAtMost R U v S j a := by
  constructor
  · intro h
    refine ⟨(rounds_iff_depth R U v S k a).mp h.1, ?_⟩
    intro j hj hd
    have ht := (rounds_iff_depth R U v S j a).mpr hd
    rw [h.2 j hj] at ht
    contradiction
  · intro h
    refine ⟨(rounds_iff_depth R U v S k a).mpr h.1, ?_⟩
    intro j hj
    cases hb : rounds R U v S j a with
    | false => rfl
    | true => exact False.elim (h.2 j hj ((rounds_iff_depth R U v S j a).mp hb))

theorem closure_iff_depth (V : List A) (hV : ∀ a, a ∈ V) (a : A) :
    closure V R U v S a = true ↔ ∃ k, DerivesAtMost R U v S k a := by
  constructor
  · intro h
    exact ⟨V.length - reached V S, (rounds_iff_depth R U v S _ a).mp h⟩
  · rintro ⟨k, hk⟩
    have hc := closure_least V hV R U v S
    exact rounds_below_closed R U v S _ hc.1 hc.2.1 k a
      ((rounds_iff_depth R U v S k a).mpr hk)

theorem closure_iff_rank (V : List A) (hV : ∀ a, a ∈ V) (a : A) :
    closure V R U v S a = true ↔ ∃ k, k ≤ V.length - reached V S ∧
      FirstRank R U v S k a := by
  constructor
  · intro h
    exact rank_exists_bounded R U v S _ a h
  · rintro ⟨k, _, hk⟩
    exact (closure_iff_depth R U v S V hV a).mpr
      ⟨k, (rounds_iff_depth R U v S k a).mp hk.1⟩

/-- Every first positive-rank arrival has an admitted edge with strictly earlier
    premise ranks. M1C will retain all such edge identities and prove transport. -/
theorem first_arrival_edge (k : Nat) (a : A) (h : FirstRank R U v S (k+1) a) :
    ∃ e ∈ R, v e = a ∧
      ∀ p ∈ U e, ∃ j, j < k+1 ∧ FirstRank R U v S j p := by
  have hs : step R U v (rounds R U v S k) a = true := h.1
  rcases (step_iff R U v _ a).mp hs with hp | ⟨e, he, hp, ht⟩
  · have hb := h.2 k (by omega)
    rw [hp] at hb
    contradiction
  · refine ⟨e, he, ht, ?_⟩
    intro p hm
    obtain ⟨j, hj, hr⟩ := rank_exists_bounded R U v S k p (hp p hm)
    exact ⟨j, by omega, hr⟩

/-- No fact in an unfounded set can be reached: no seed in the set, and every
    admitted rule entering the set needs at least one premise in the set. -/
theorem unfounded_never_reached (X : A → Prop)
    (hS : ∀ a, X a → S a = false)
    (hR : ∀ e ∈ R, X (v e) → ∃ p ∈ U e, X p) :
    ∀ k a, X a → rounds R U v S k a = false := by
  intro k
  induction k with
  | zero => exact hS
  | succ k ih =>
    intro a ha
    change step R U v (rounds R U v S k) a = false
    cases hb : step R U v (rounds R U v S k) a with
    | false => rfl
    | true =>
      rcases (step_iff R U v _ a).mp hb with hp | ⟨e, he, hp, ht⟩
      · have hn := ih a ha
        rw [hp] at hn
        contradiction
      · obtain ⟨p, hm, hx⟩ := hR e he (by rw [ht]; exact ha)
        have hn := ih p hx
        rw [hp p hm] at hn
        contradiction

theorem unfounded_outside_closure (V : List A) (X : A → Prop)
    (hS : ∀ a, X a → S a = false)
    (hR : ∀ e ∈ R, X (v e) → ∃ p ∈ U e, X p)
    (a : A) (ha : X a) :
    closure V R U v S a = false :=
  unfounded_never_reached R U v S X hS hR _ a ha

end

def cyclePremises (e : Bool) : List Bool := [!e]
def cycleTarget (e : Bool) : Bool := e
def emptySeed (_ : Bool) : Bool := false

theorem two_cycle_control :
    ∀ k a, rounds [false,true] cyclePremises cycleTarget emptySeed k a = false := by
  intro k a
  exact unfounded_never_reached [false,true] cyclePremises cycleTarget emptySeed (fun _ => True)
    (fun _ _ => rfl) (fun e _ _ => ⟨!e, by simp [cyclePremises], trivial⟩) k a trivial

theorem seeded_cycle_control :
    rounds [false,true] cyclePremises cycleTarget (fun a => a) 1 false = true ∧
    rounds [false,true] cyclePremises cycleTarget (fun a => a) 1 true = true := by
  decide

def entryPremises (e : Bool) : List Bool := if e then [false] else []
def entryTarget (e : Bool) : Bool := e

theorem empty_entry_control :
    FirstRank [false,true] entryPremises entryTarget emptySeed 1 false ∧
    FirstRank [false,true] entryPremises entryTarget emptySeed 2 true := by
  constructor
  · refine ⟨by decide, ?_⟩
    intro j hj
    have h : j = 0 := by omega
    subst j
    decide
  · refine ⟨by decide, ?_⟩
    intro j hj
    have h : j = 0 ∨ j = 1 := by omega
    rcases h with h | h <;> subst j <;> decide

theorem empty_depth_control (k : Nat) (a : Empty) :
    ¬ DerivesAtMost ([] : List Empty) (fun e => nomatch e)
      (fun e => nomatch e) (fun a => nomatch a) k a := nomatch a

end RI.NativeDepth
