/-
M1C separately stated typed contract. Same author; not independent review.
-/
import M1C
set_option warningAsError true
namespace RI.M1CContract
open RI.NativeClosure RI.NativeDepth RI.NativeWitness

section
variable {A E : Type} [DecidableEq A]
variable (R : List E) (U : E → List A) (v : E → A) (S : A → Bool)

theorem exact_previous_layer (k : Nat) (a : A) (e : E)
    (hk : FirstRank R U v S (k+1) a) :
    Witness R U v S a e ↔ e ∈ R ∧ v e = a ∧
      ∀ p ∈ U e, rounds R U v S k p = true :=
  witness_at_rank R U v S k a e hk

theorem exact_enumeration (k : Nat) (a : A) (e : E)
    (hk : FirstRank R U v S (k+1) a) :
    e ∈ witnessEdges R U v S k a ↔ Witness R U v S a e :=
  enumerate_exact R U v S k a e hk

theorem existence (V : List A) (hV : ∀ a, a ∈ V) (a : A)
    (hc : closure V R U v S a = true) (hs : S a = false) :
    ∃ e, Witness R U v S a e :=
  nonseed_has_witness R U v S V hV a hc hs

theorem excludes_seeds (a : A) (e : E) :
    Witness R U v S a e → S a = false :=
  witness_nonseed R U v S a e

theorem excludes_unreached (V : List A) (hV : ∀ a, a ∈ V) (a : A) (e : E) :
    Witness R U v S a e → closure V R U v S a = true :=
  witness_reached R U v S V hV a e

theorem retains_parallel (k : Nat) (a : A) (e f : E)
    (hk : FirstRank R U v S (k+1) a) (hf : f ∈ R)
    (ht : v f = v e) (hp : ∀ p, p ∈ U f ↔ p ∈ U e) :
    Witness R U v S a e → Witness R U v S a f :=
  parallel_preserved R U v S k a e f hk hf ht hp

theorem strict_dependency (p a : A) :
    Dependency R U v S p a →
      ∃ j k, FirstRank R U v S j p ∧ FirstRank R U v S k a ∧ j < k :=
  dependency_ranks R U v S p a

theorem acyclic (a : A) : ¬ Path (Dependency R U v S) a a :=
  witness_acyclic R U v S a
end

section
variable {A E B F : Type} [DecidableEq A] [DecidableEq B]
variable {R : List E} {U : E → List A} {v : E → A} {S : A → Bool}
variable {R' : List F} {U' : F → List B} {v' : F → B} {S' : B → Bool}
variable (h : Relabel R U v S R' U' v' S')

theorem layer_equivariance (k : Nat) (a : A) :
    rounds R' U' v' S' k (h.fact a) = rounds R U v S k a :=
  rounds_transport h k a

theorem rank_equivariance (k : Nat) (a : A) :
    FirstRank R' U' v' S' k (h.fact a) ↔ FirstRank R U v S k a :=
  rank_transport h k a

theorem closure_equivariance (V : List A) (V' : List B)
    (hV : ∀ a, a ∈ V) (hV' : ∀ b, b ∈ V') (a : A) :
    closure V' R' U' v' S' (h.fact a) = true ↔ closure V R U v S a = true :=
  closure_transport h V V' hV hV' a

theorem witness_equivariance (a : A) (e : E) :
    Witness R U v S a e ↔ Witness R' U' v' S' (h.fact a) (h.edge e) :=
  witness_transport h a e

theorem complete_family_image (a : A) (f : F) :
    Witness R' U' v' S' (h.fact a) f ↔
      ∃ e, Witness R U v S a e ∧ h.edge e = f :=
  whole_family_transport h a f
end

theorem both_parallel :
    witnessEdges [false,true] parallelPrem parallelTarget parallelSeed 0 true = [false,true] ∧
    Witness [false,true] parallelPrem parallelTarget parallelSeed true false ∧
    Witness [false,true] parallelPrem parallelTarget parallelSeed true true :=
  both_parallel_control

theorem swap_symmetry (e : Bool) :
    Witness [false,true] parallelPrem parallelTarget parallelSeed true e ↔
      Witness [false,true] parallelPrem parallelTarget parallelSeed true (!e) :=
  parallel_swap_control e

theorem impossible_singleton :
    ¬ ∃ e : Bool, Witness [false,true] parallelPrem parallelTarget parallelSeed true e ∧
      swapParallel.edge e = e :=
  no_equivariant_singleton

theorem later_edge_retained_in_input :
    (2 : Fin 3) ∈ [0,1,2] ∧
    (∀ p ∈ latePrem 2, rounds [0,1,2] latePrem lateTarget lateSeed 1 p = true) ∧
    ¬ Witness [0,1,2] latePrem lateTarget lateSeed 1 2 ∧
    witnessEdges [0,1,2] latePrem lateTarget lateSeed 0 1 = [0] :=
  later_edge_control

theorem membership_does_not_recover_witnesses :
    closure [false,true] [false,true] parallelPrem parallelTarget parallelSeed =
      closure [false,true] [false] parallelPrem parallelTarget parallelSeed ∧
    Witness [false,true] parallelPrem parallelTarget parallelSeed true true ∧
    ¬ Witness [false] parallelPrem parallelTarget parallelSeed true true :=
  equal_closure_different_witness_control

end RI.M1CContract

#print axioms RI.M1CContract.exact_previous_layer
#print axioms RI.M1CContract.exact_enumeration
#print axioms RI.M1CContract.existence
#print axioms RI.M1CContract.excludes_seeds
#print axioms RI.M1CContract.excludes_unreached
#print axioms RI.M1CContract.retains_parallel
#print axioms RI.M1CContract.strict_dependency
#print axioms RI.M1CContract.acyclic
#print axioms RI.M1CContract.layer_equivariance
#print axioms RI.M1CContract.rank_equivariance
#print axioms RI.M1CContract.closure_equivariance
#print axioms RI.M1CContract.witness_equivariance
#print axioms RI.M1CContract.complete_family_image
#print axioms RI.M1CContract.both_parallel
#print axioms RI.M1CContract.swap_symmetry
#print axioms RI.M1CContract.impossible_singleton
#print axioms RI.M1CContract.later_edge_retained_in_input
#print axioms RI.M1CContract.membership_does_not_recover_witnesses
#eval "M1C_CONTRACT_COMPLETE"
