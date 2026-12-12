/-
M1B typed contract. Same-author frozen statement consumer, not independent
review. Explicit conclusions retain the bounded derivation and rank semantics.
-/
import M1B

set_option warningAsError true

namespace RI.M1BContract
open RI.NativeClosure RI.NativeDepth

section
variable {A E : Type} [DecidableEq A]
variable (R : List E) (U : E → List A) (v : E → A) (S : A → Bool)

theorem depth_iff (k : Nat) (a : A) :
    rounds R U v S k a = true ↔ DerivesAtMost R U v S k a :=
  rounds_iff_depth R U v S k a

theorem layer_inclusion (j k : Nat) (h : j ≤ k) :
    ∀ a, rounds R U v S j a = true → rounds R U v S k a = true :=
  rounds_monotone R U v S j k h

theorem first_rank_exists (k : Nat) (a : A) :
    rounds R U v S k a = true → ∃ j, j ≤ k ∧
      rounds R U v S j a = true ∧
      ∀ i, i < j → rounds R U v S i a = false :=
  rank_exists_bounded R U v S k a

theorem first_rank_unique (a : A) (j k : Nat)
    (hj : rounds R U v S j a = true ∧ ∀ i, i < j → rounds R U v S i a = false)
    (hk : rounds R U v S k a = true ∧ ∀ i, i < k → rounds R U v S i a = false) :
    j = k := rank_unique R U v S hj hk

theorem seed_iff_rank_zero (a : A) :
    FirstRank R U v S 0 a ↔ S a = true :=
  rank_zero R U v S a

theorem minimum_depth (k : Nat) (a : A) :
    (rounds R U v S k a = true ∧ ∀ i, i < k → rounds R U v S i a = false) ↔
      DerivesAtMost R U v S k a ∧ ∀ i, i < k → ¬ DerivesAtMost R U v S i a :=
  rank_iff_min_depth R U v S k a

theorem closed_iff_derivable (V : List A) (hV : ∀ a, a ∈ V) (a : A) :
    closure V R U v S a = true ↔ ∃ k, DerivesAtMost R U v S k a :=
  closure_iff_depth R U v S V hV a

theorem closed_iff_bounded_rank (V : List A) (hV : ∀ a, a ∈ V) (a : A) :
    closure V R U v S a = true ↔ ∃ k, k ≤ V.length - reached V S ∧
      rounds R U v S k a = true ∧ ∀ j, j < k → rounds R U v S j a = false :=
  closure_iff_rank R U v S V hV a

theorem earliest_edge (k : Nat) (a : A)
    (h : rounds R U v S (k+1) a = true ∧
      ∀ j, j < k+1 → rounds R U v S j a = false) :
    ∃ e ∈ R, v e = a ∧ ∀ p ∈ U e, ∃ j, j < k+1 ∧
      rounds R U v S j p = true ∧ ∀ i, i < j → rounds R U v S i p = false :=
  first_arrival_edge R U v S k a h

theorem unfounded_all_rounds (X : A → Prop)
    (hS : ∀ a, X a → S a = false)
    (hR : ∀ e ∈ R, X (v e) → ∃ p ∈ U e, X p) :
    ∀ k a, X a → rounds R U v S k a = false :=
  unfounded_never_reached R U v S X hS hR

theorem unfounded_closed (V : List A) (X : A → Prop)
    (hS : ∀ a, X a → S a = false)
    (hR : ∀ e ∈ R, X (v e) → ∃ p ∈ U e, X p)
    (a : A) (ha : X a) : closure V R U v S a = false :=
  unfounded_outside_closure R U v S V X hS hR a ha

end

theorem cycle_no_entry :
    ∀ k a, rounds [false,true] cyclePremises cycleTarget emptySeed k a = false :=
  two_cycle_control

theorem cycle_seed_entry :
    rounds [false,true] cyclePremises cycleTarget (fun a => a) 1 false = true ∧
    rounds [false,true] cyclePremises cycleTarget (fun a => a) 1 true = true :=
  seeded_cycle_control

theorem empty_premise_entry :
    FirstRank [false,true] entryPremises entryTarget emptySeed 1 false ∧
    FirstRank [false,true] entryPremises entryTarget emptySeed 2 true :=
  empty_entry_control

theorem empty_type (k : Nat) (a : Empty) :
    ¬ DerivesAtMost ([] : List Empty) (fun e => nomatch e)
      (fun e => nomatch e) (fun a => nomatch a) k a :=
  empty_depth_control k a

end RI.M1BContract

#print axioms RI.M1BContract.depth_iff
#print axioms RI.M1BContract.layer_inclusion
#print axioms RI.M1BContract.first_rank_exists
#print axioms RI.M1BContract.first_rank_unique
#print axioms RI.M1BContract.seed_iff_rank_zero
#print axioms RI.M1BContract.minimum_depth
#print axioms RI.M1BContract.closed_iff_derivable
#print axioms RI.M1BContract.closed_iff_bounded_rank
#print axioms RI.M1BContract.earliest_edge
#print axioms RI.M1BContract.unfounded_all_rounds
#print axioms RI.M1BContract.unfounded_closed
#print axioms RI.M1BContract.cycle_no_entry
#print axioms RI.M1BContract.cycle_seed_entry
#print axioms RI.M1BContract.empty_premise_entry
#print axioms RI.M1BContract.empty_type
#eval "M1B_CONTRACT_COMPLETE"
