/-
M1C: native edge-indexed earliest-rank witness family and transport.
F1-P2/P4, P-RANK and P-TRANSPORT of the existing L1 proof dossier.
M1A/M1B supply all closure and rank mathematics. No QSD/Mathlib.
A is the validated fact carrier and E the original edge-instance ID type.
Admission and semantic/provenance transport are external hypotheses.
-/
import M1B

set_option warningAsError true

namespace RI.NativeWitness
open RI.NativeClosure RI.NativeDepth

section
variable {A E : Type} [DecidableEq A]
variable (R : List E) (U : E → List A) (v : E → A) (S : A → Bool)

/-- All earliest-rank justifications, never an arbitrary selected edge. -/
def Witness (a : A) (e : E) : Prop :=
  e ∈ R ∧ v e = a ∧
    ∃ k, FirstRank R U v S (k+1) a ∧
      ∀ p ∈ U e, ∃ j, j < k+1 ∧ FirstRank R U v S j p

theorem witness_at_rank (k : Nat) (a : A) (e : E)
    (h : FirstRank R U v S (k+1) a) :
    Witness R U v S a e ↔
      e ∈ R ∧ v e = a ∧ ∀ p ∈ U e, rounds R U v S k p = true := by
  constructor
  · rintro ⟨he, ht, l, hl, hp⟩
    have hkl := rank_unique R U v S hl h
    have hlk : l = k := by omega
    subst l
    refine ⟨he, ht, ?_⟩
    intro p hm
    obtain ⟨j, hj, hr⟩ := hp p hm
    exact rounds_monotone R U v S j k (by omega) p hr.1
  · rintro ⟨he, ht, hp⟩
    refine ⟨he, ht, k, h, ?_⟩
    intro p hm
    obtain ⟨j, hj, hr⟩ := rank_exists_bounded R U v S k p (hp p hm)
    exact ⟨j, by omega, hr⟩

/-- Enumerate all original IDs satisfying the witness predicate at the
    supplied positive first rank k+1. No deduplication by rule shape. -/
def witnessEdges (k : Nat) (a : A) : List E :=
  R.filter fun e => decide (v e = a) && (U e).all (rounds R U v S k)

theorem enumerate_exact (k : Nat) (a : A) (e : E)
    (h : FirstRank R U v S (k+1) a) :
    e ∈ witnessEdges R U v S k a ↔ Witness R U v S a e := by
  rw [witness_at_rank R U v S k a e h]
  simp only [witnessEdges, List.mem_filter, Bool.and_eq_true, decide_eq_true_eq,
    List.all_eq_true]

theorem nonseed_has_witness (V : List A) (hV : ∀ a, a ∈ V)
    (a : A) (hc : closure V R U v S a = true) (hs : S a = false) :
    ∃ e, Witness R U v S a e := by
  obtain ⟨k, _, hk⟩ := (closure_iff_rank R U v S V hV a).mp hc
  cases k with
  | zero =>
    have ht := (rank_zero R U v S a).mp hk
    rw [hs] at ht
    contradiction
  | succ k =>
    obtain ⟨e, he, ht, hp⟩ := first_arrival_edge R U v S k a hk
    exact ⟨e, he, ht, k, hk, hp⟩

theorem witness_nonseed (a : A) (e : E) (h : Witness R U v S a e) :
    S a = false := by
  obtain ⟨_, _, k, hk, _⟩ := h
  exact hk.2 0 (by omega)

theorem witness_reached (V : List A) (hV : ∀ a, a ∈ V)
    (a : A) (e : E) (h : Witness R U v S a e) :
    closure V R U v S a = true := by
  obtain ⟨_, _, k, hk, _⟩ := h
  exact (closure_iff_depth R U v S V hV a).mpr
    ⟨k+1, (rounds_iff_depth R U v S (k+1) a).mp hk.1⟩

theorem parallel_preserved (k : Nat) (a : A) (e f : E)
    (h : FirstRank R U v S (k+1) a) (hf : f ∈ R)
    (hv : v f = v e) (hu : ∀ p, p ∈ U f ↔ p ∈ U e)
    (he : Witness R U v S a e) : Witness R U v S a f := by
  obtain ⟨_, ht, hp⟩ := (witness_at_rank R U v S k a e h).mp he
  exact (witness_at_rank R U v S k a f h).mpr
    ⟨hf, hv.trans ht, fun p hm => hp p ((hu p).mp hm)⟩

def Dependency (p a : A) : Prop :=
  ∃ e, Witness R U v S a e ∧ p ∈ U e

theorem dependency_ranks (p a : A) (h : Dependency R U v S p a) :
    ∃ j k, FirstRank R U v S j p ∧ FirstRank R U v S k a ∧ j < k := by
  obtain ⟨e, ⟨_, _, k, hk, hp⟩, hm⟩ := h
  obtain ⟨j, hj, hr⟩ := hp p hm
  exact ⟨j, k+1, hr, hk, hj⟩

inductive Path (D : A → A → Prop) : A → A → Prop where
  | single {p a : A} : D p a → Path D p a
  | cons {p b a : A} : D p b → Path D b a → Path D p a

theorem path_ranks {p a : A} (h : Path (Dependency R U v S) p a) :
    ∃ j k, FirstRank R U v S j p ∧ FirstRank R U v S k a ∧ j < k := by
  induction h with
  | single h => exact dependency_ranks R U v S _ _ h
  | cons h _ ih =>
    obtain ⟨j, l, hj, hl, hjl⟩ := dependency_ranks R U v S _ _ h
    obtain ⟨m, k, hm, hk, hmk⟩ := ih
    have heq := rank_unique R U v S hl hm
    exact ⟨j, k, hj, hk, by omega⟩

theorem witness_acyclic (a : A) : ¬ Path (Dependency R U v S) a a := by
  intro h
  obtain ⟨j, k, hj, hk, hlt⟩ := path_ranks R U v S h
  have heq := rank_unique R U v S hj hk
  omega
end

/-- Admissible mathematical relabeling of the fact and original edge ID
    types. Set-valued incidence is preserved by membership, not list order.
    No assertion that actual schema records satisfy these conditions. -/
structure Relabel {A E B F : Type}
    (R : List E) (U : E → List A) (v : E → A) (S : A → Bool)
    (R' : List F) (U' : F → List B) (v' : F → B) (S' : B → Bool) where
  fact : A → B
  edge : E → F
  fact_inj : ∀ {a b}, fact a = fact b → a = b
  fact_surj : ∀ b, ∃ a, fact a = b
  edge_inj : ∀ {e f}, edge e = edge f → e = f
  edge_surj : ∀ f, ∃ e, edge e = f
  admitted : ∀ e, e ∈ R ↔ edge e ∈ R'
  prem : ∀ e, e ∈ R → ∀ p, p ∈ U e ↔ fact p ∈ U' (edge e)
  tgt : ∀ e, e ∈ R → v' (edge e) = fact (v e)
  seed : ∀ a, S' (fact a) = S a

section
variable {A E B F : Type} [DecidableEq A] [DecidableEq B]
variable {R : List E} {U : E → List A} {v : E → A} {S : A → Bool}
variable {R' : List F} {U' : F → List B} {v' : F → B} {S' : B → Bool}
variable (h : Relabel R U v S R' U' v' S')

theorem rounds_transport : ∀ k a,
    rounds R' U' v' S' k (h.fact a) = rounds R U v S k a := by
  intro k
  induction k with
  | zero => exact h.seed
  | succ k ih =>
    intro a
    have hiff :
        step R' U' v' (rounds R' U' v' S' k) (h.fact a) = true ↔
        step R U v (rounds R U v S k) a = true := by
      rw [step_iff, step_iff]
      constructor
      · rintro (hs | ⟨f, hf, hp, ht⟩)
        · exact Or.inl (by rwa [ih a] at hs)
        · obtain ⟨e, heq⟩ := h.edge_surj f
          rw [← heq] at hf hp ht
          have he := (h.admitted e).mpr hf
          refine Or.inr ⟨e, he, ?_, ?_⟩
          · intro p hm
            have hh := hp (h.fact p) ((h.prem e he p).mp hm)
            rwa [ih p] at hh
          · apply h.fact_inj
            rwa [h.tgt e he] at ht
      · rintro (hs | ⟨e, he, hp, ht⟩)
        · exact Or.inl (by rwa [ih a])
        · refine Or.inr ⟨h.edge e, (h.admitted e).mp he, ?_, ?_⟩
          · intro b hb
            obtain ⟨p, hpq⟩ := h.fact_surj b
            rw [← hpq] at hb ⊢
            rw [ih p]
            exact hp p ((h.prem e he p).mpr hb)
          · rw [h.tgt e he, ht]
    change step R' U' v' (rounds R' U' v' S' k) (h.fact a) =
      step R U v (rounds R U v S k) a
    cases hl : step R' U' v' (rounds R' U' v' S' k) (h.fact a) <;>
      cases hr : step R U v (rounds R U v S k) a
    · rfl
    · have hh := hiff.mpr hr
      rw [hl] at hh
      contradiction
    · have hh := hiff.mp hl
      rw [hr] at hh
      contradiction
    · rfl

theorem rank_transport (k : Nat) (a : A) :
    FirstRank R' U' v' S' k (h.fact a) ↔ FirstRank R U v S k a := by
  unfold FirstRank
  simp only [rounds_transport h]

theorem closure_transport (V : List A) (V' : List B)
    (hV : ∀ a, a ∈ V) (hV' : ∀ b, b ∈ V') (a : A) :
    closure V' R' U' v' S' (h.fact a) = true ↔ closure V R U v S a = true := by
  constructor
  · intro hc
    obtain ⟨k, _, hk⟩ := (closure_iff_rank R' U' v' S' V' hV' _).mp hc
    exact (closure_iff_depth R U v S V hV a).mpr
      ⟨k, (rounds_iff_depth R U v S k a).mp ((rank_transport h k a).mp hk).1⟩
  · intro hc
    obtain ⟨k, _, hk⟩ := (closure_iff_rank R U v S V hV a).mp hc
    exact (closure_iff_depth R' U' v' S' V' hV' _).mpr
      ⟨k, (rounds_iff_depth R' U' v' S' k _).mp ((rank_transport h k a).mpr hk).1⟩

theorem witness_transport (a : A) (e : E) :
    Witness R U v S a e ↔ Witness R' U' v' S' (h.fact a) (h.edge e) := by
  constructor
  · rintro ⟨he, ht, k, hk, hp⟩
    refine ⟨(h.admitted e).mp he, by rw [h.tgt e he, ht], k,
      (rank_transport h k.succ a).mpr hk, ?_⟩
    intro b hb
    obtain ⟨p, heq⟩ := h.fact_surj b
    rw [← heq] at hb ⊢
    obtain ⟨j, hj, hr⟩ := hp p ((h.prem e he p).mpr hb)
    exact ⟨j, hj, (rank_transport h j p).mpr hr⟩
  · rintro ⟨he', ht, k, hk, hp⟩
    have he := (h.admitted e).mpr he'
    refine ⟨he, h.fact_inj (by rwa [h.tgt e he] at ht), k,
      (rank_transport h k.succ a).mp hk, ?_⟩
    intro p hm
    obtain ⟨j, hj, hr⟩ := hp (h.fact p) ((h.prem e he p).mp hm)
    exact ⟨j, hj, (rank_transport h j p).mp hr⟩

theorem whole_family_transport (a : A) (f : F) :
    Witness R' U' v' S' (h.fact a) f ↔
      ∃ e, Witness R U v S a e ∧ h.edge e = f := by
  constructor
  · intro hw
    obtain ⟨e, heq⟩ := h.edge_surj f
    rw [← heq] at hw
    exact ⟨e, (witness_transport h a e).mpr hw, heq⟩
  · rintro ⟨e, hw, heq⟩
    rw [← heq]
    exact (witness_transport h a e).mp hw
end

def parallelPrem (_ : Bool) : List Bool := [false]
def parallelTarget (_ : Bool) : Bool := true
def parallelSeed (a : Bool) : Bool := !a

theorem parallel_rank : FirstRank [false,true] parallelPrem parallelTarget parallelSeed 1 true := by
  refine ⟨by decide, ?_⟩
  intro j hj
  have h : j = 0 := by omega
  subst j
  decide

theorem both_parallel_control :
    witnessEdges [false,true] parallelPrem parallelTarget parallelSeed 0 true = [false,true] ∧
    Witness [false,true] parallelPrem parallelTarget parallelSeed true false ∧
    Witness [false,true] parallelPrem parallelTarget parallelSeed true true := by
  refine ⟨by decide, ?_, ?_⟩
  · exact (enumerate_exact _ _ _ _ 0 true false parallel_rank).mp (by decide)
  · exact (enumerate_exact _ _ _ _ 0 true true parallel_rank).mp (by decide)

def swapParallel : Relabel [false,true] parallelPrem parallelTarget parallelSeed
    [false,true] parallelPrem parallelTarget parallelSeed where
  fact := id
  edge := Bool.not
  fact_inj := fun h => h
  fact_surj := fun b => ⟨b, rfl⟩
  edge_inj := by
    intro e f h
    cases e <;> cases f <;> simp_all
  edge_surj := fun e => ⟨!e, by cases e <;> rfl⟩
  admitted := by intro e; cases e <;> decide
  prem := by intro e he p; rfl
  tgt := by intro e he; rfl
  seed := fun _ => rfl

theorem parallel_swap_control (e : Bool) :
    Witness [false,true] parallelPrem parallelTarget parallelSeed true e ↔
      Witness [false,true] parallelPrem parallelTarget parallelSeed true (!e) :=
  witness_transport swapParallel true e

/-- A selector of exactly one of two parallel instances cannot be invariant
    under their swap when the fact and all other semantic inputs are fixed. -/
theorem no_equivariant_singleton :
    ¬ ∃ e : Bool, Witness [false,true] parallelPrem parallelTarget parallelSeed true e ∧
      swapParallel.edge e = e := by
  rintro ⟨e, _, he⟩
  cases e <;> contradiction

def latePrem (e : Fin 3) : List (Fin 3) := if e = 2 then [2] else [0]
def lateTarget (e : Fin 3) : Fin 3 := if e = 1 then 2 else 1
def lateSeed (a : Fin 3) : Bool := decide (a = 0)

theorem late_rank : FirstRank [0,1,2] latePrem lateTarget lateSeed 1 1 := by
  refine ⟨by decide, ?_⟩
  intro j hj
  have h : j = 0 := by omega
  subst j
  decide

theorem later_edge_control :
    (2 : Fin 3) ∈ [0,1,2] ∧
    (∀ p ∈ latePrem 2, rounds [0,1,2] latePrem lateTarget lateSeed 1 p = true) ∧
    ¬ Witness [0,1,2] latePrem lateTarget lateSeed 1 2 ∧
    witnessEdges [0,1,2] latePrem lateTarget lateSeed 0 1 = [0] := by
  refine ⟨by decide, ?_, ?_, by decide⟩
  · intro p hp
    have heq : p = 2 := by simpa [latePrem] using hp
    subst p
    decide
  · intro hw
    have hm := (enumerate_exact _ _ _ _ 0 1 2 late_rank).mpr hw
    have hfalse : ¬ (2 : Fin 3) ∈ witnessEdges [0,1,2] latePrem lateTarget lateSeed 0 1 := by decide
    exact hfalse hm

theorem equal_closure_different_witness_control :
    closure [false,true] [false,true] parallelPrem parallelTarget parallelSeed =
      closure [false,true] [false] parallelPrem parallelTarget parallelSeed ∧
    Witness [false,true] parallelPrem parallelTarget parallelSeed true true ∧
    ¬ Witness [false] parallelPrem parallelTarget parallelSeed true true := by
  refine ⟨?_, both_parallel_control.2.2, ?_⟩
  · funext a
    cases a <;> decide
  · intro hw
    have hn : ¬ true ∈ ([false] : List Bool) := by decide
    exact hn hw.1

end RI.NativeWitness
