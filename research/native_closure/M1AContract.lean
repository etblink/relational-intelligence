/-
M1A R1 independently stated contract roots for native positive closure.
This file is frozen separately from the candidate; same author, not an
independent external referee. No QSD or Mathlib dependency.
-/
import M1A

set_option warningAsError true

namespace RI.M1AContract
open RI.NativeClosure

theorem reflection {A E : Type} [DecidableEq A] (R : List E)
    (U : E → List A) (v : E → A) (S : A → Bool) (a : A) :
    step R U v S a = true ↔
      S a = true ∨ ∃ e ∈ R, (∀ p ∈ U e, S p = true) ∧ v e = a :=
  step_iff R U v S a

theorem inflationary {A E : Type} [DecidableEq A] (R : List E)
    (U : E → List A) (v : E → A) (S : A → Bool) :
    ∀ a, S a = true → step R U v S a = true :=
  step_extensive R U v S

theorem monotone {A E : Type} [DecidableEq A] (R : List E)
    (U : E → List A) (v : E → A) (S T : A → Bool)
    (h : ∀ a, S a = true → T a = true) :
    ∀ a, step R U v S a = true → step R U v T a = true :=
  step_monotone R U v h

theorem finite_bound {A E : Type} [DecidableEq A] (V : List A)
    (cover : ∀ a, a ∈ V) (_distinct : V.Nodup)
    (R : List E) (U : E → List A) (v : E → A) (S : A → Bool) :
    step R U v (rounds R U v S (V.length - reached V S)) =
      rounds R U v S (V.length - reached V S) :=
  stabilization V cover R U v S

theorem seed_count {A : Type} (V : List A) (S : A → Bool) :
    missing V S + reached V S = V.length :=
  missing_plus_reached V S

theorem least_closed {A E : Type} [DecidableEq A] (V : List A)
    (cover : ∀ a, a ∈ V) (R : List E)
    (U : E → List A) (v : E → A) (S : A → Bool) :
    (∀ a, S a = true → closure V R U v S a = true) ∧
    (∀ e ∈ R, (∀ p ∈ U e, closure V R U v S p = true) →
      closure V R U v S (v e) = true) ∧
    (∀ Q : A → Bool, (∀ a, S a = true → Q a = true) →
      (∀ e ∈ R, (∀ p ∈ U e, Q p = true) → Q (v e) = true) →
      ∀ a, closure V R U v S a = true → Q a = true) :=
  closure_least V cover R U v S

theorem intersection {A E : Type} [DecidableEq A] (V : List A)
    (cover : ∀ a, a ∈ V) (R : List E)
    (U : E → List A) (v : E → A) (S : A → Bool) (a : A) :
    closure V R U v S a = true ↔
      ∀ Q : A → Bool, (∀ p, S p = true → Q p = true) →
      (∀ e ∈ R, (∀ p ∈ U e, Q p = true) → Q (v e) = true) →
      Q a = true :=
  closure_intersection V cover R U v S a

theorem idempotent {A E : Type} [DecidableEq A] (V : List A)
    (cover : ∀ a, a ∈ V) (R : List E)
    (U : E → List A) (v : E → A) (S : A → Bool) :
    closure V R U v (closure V R U v S) = closure V R U v S :=
  closure_idempotent V cover R U v S

theorem fixed_round_control :
    rounds [false,true] chainPremises chainTarget chainSeed 1 2 = false ∧
    rounds [false,true] chainPremises chainTarget
      (rounds [false,true] chainPremises chainTarget chainSeed 1) 1 2 = true :=
  fixed_round_not_idempotent

theorem empty_control :
    closure ([] : List Empty) ([] : List Empty)
      (fun e => nomatch e) (fun e => nomatch e) (fun a => nomatch a) =
      (fun a => nomatch a) :=
  empty_carrier_control

end RI.M1AContract

#print axioms RI.M1AContract.reflection
#print axioms RI.M1AContract.inflationary
#print axioms RI.M1AContract.monotone
#print axioms RI.M1AContract.finite_bound
#print axioms RI.M1AContract.seed_count
#print axioms RI.M1AContract.least_closed
#print axioms RI.M1AContract.intersection
#print axioms RI.M1AContract.idempotent
#print axioms RI.M1AContract.fixed_round_control
#print axioms RI.M1AContract.empty_control
#eval "M1A_CONTRACT_COMPLETE"
