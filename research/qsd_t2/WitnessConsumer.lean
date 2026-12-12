/-
RI QSD-T2 R2: F5 finite pair-coverage bridge.
Donor: Sophontic Inc., Julian D. Michels, QSD 0.13.0,
97bbd423779f41859f4a05fd47658cad5cb86269 (Lean CC BY 4.0; no patent grant).
Original recipient-side construction; no model or LAB-0 access.
-/
import QSD.EpochI

set_option warningAsError true

namespace RI.QSDWitness

-- Distinct witness IDs can carry different output types.
def Covers {B I : Type} {Y : I → Type} (observe : (i : I) → B → Y i)
    (W : List I) (R : List (B × B)) : Prop :=
  ∀ p ∈ R, ∃ i ∈ W, observe i p.1 ≠ observe i p.2

-- None is a fresh formal reference, not a branch or a mechanism.
-- An actual pair passes an obligation precisely when it is still unresolved.
def obligation {B I : Type} {Y : I → Type} [∀ i, DecidableEq (Y i)]
    (observe : (i : I) → B → Y i) (i : I) : Option (B × B) → Bool
  | none => true
  | some p => decide (observe i p.1 = observe i p.2)

def obligations {B I : Type} {Y : I → Type} [∀ i, DecidableEq (Y i)]
    (observe : (i : I) → B → Y i) (W : List I) :
    List (Option (B × B) → Bool) := W.map (obligation observe)

def rivals {B : Type} (R : List (B × B)) : List (Option (B × B)) :=
  R.map some

theorem reference_sound {B I : Type} {Y : I → Type} [∀ i, DecidableEq (Y i)]
    (observe : (i : I) → B → Y i) (W : List I) :
    ∀ ob ∈ obligations observe W, ob none = true := by
  intro ob hob
  obtain ⟨i, _, rfl⟩ := List.mem_map.mp hob
  rfl

theorem coverage_iff_relative_complete {B I : Type} {Y : I → Type}
    [∀ i, DecidableEq (Y i)] (observe : (i : I) → B → Y i)
    (W : List I) (R : List (B × B)) :
    Covers observe W R ↔ QSD.EpochI.CompletenessRelativeToClass
      (obligations observe W) none (rivals R) := by
  constructor
  · intro h
    refine ⟨reference_sound observe W, ?_⟩
    intro p hp
    obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hp
    obtain ⟨i, hi, hne⟩ := h q hq
    exact ⟨obligation observe i, List.mem_map.mpr ⟨i, hi, rfl⟩, by
      simp [obligation, hne]⟩
  · intro h p hp
    obtain ⟨ob, hob, hfalse⟩ := h.2 (some p) (List.mem_map.mpr ⟨p, hp, rfl⟩)
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hob
    refine ⟨i, hi, ?_⟩
    intro heq
    simp [obligation, heq] at hfalse

theorem coverage_iff_residue_empty {B I : Type} {Y : I → Type}
    [∀ i, DecidableEq (Y i)] (observe : (i : I) → B → Y i)
    (W : List I) (R : List (B × B)) :
    Covers observe W R ↔ QSD.EpochI.unseparatedImpostors
      (obligations observe W) (rivals R) = [] :=
  (coverage_iff_relative_complete observe W R).trans
    (QSD.EpochI.completenessRelativeToClass_iff_unseparated_nil
      (obligations observe W) none (rivals R) (reference_sound observe W))

theorem residue_pair_iff {B I : Type} {Y : I → Type}
    [∀ i, DecidableEq (Y i)] (observe : (i : I) → B → Y i)
    (W : List I) (R : List (B × B)) (p : B × B) :
    some p ∈ QSD.EpochI.unseparatedImpostors
      (obligations observe W) (rivals R) ↔
      p ∈ R ∧ ∀ i ∈ W, observe i p.1 = observe i p.2 := by
  unfold QSD.EpochI.unseparatedImpostors
  rw [List.mem_filter]
  constructor
  · rintro ⟨hp, hall⟩
    obtain ⟨q, hq, heq⟩ := List.mem_map.mp hp
    have hqp : q = p := Option.some.inj heq
    subst q
    refine ⟨hq, ?_⟩
    intro i hi
    have h := (List.all_eq_true.mp hall) (obligation observe i)
      (List.mem_map.mpr ⟨i, hi, rfl⟩)
    simpa [obligation] using h
  · rintro ⟨hp, hall⟩
    refine ⟨List.mem_map.mpr ⟨p, hp, rfl⟩, List.all_eq_true.mpr ?_⟩
    intro ob hob
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hob
    simp [obligation, hall i hi]

-- Delete a witness by identity, including repeated occurrences of that ID.
def without {I : Type} [DecidableEq I] (W : List I) (i : I) : List I :=
  W.filter fun j => decide (j ≠ i)

def PrivatePair {B I : Type} {Y : I → Type}
    (observe : (i : I) → B → Y i) (W : List I) (R : List (B × B)) (i : I) : Prop :=
  ∃ p ∈ R, observe i p.1 ≠ observe i p.2 ∧
    ∀ j ∈ W, j ≠ i → observe j p.1 = observe j p.2

theorem deletion_failure_iff_private {B I : Type} {Y : I → Type} [DecidableEq I]
    (observe : (i : I) → B → Y i) (W : List I) (R : List (B × B)) (i : I)
    (hcover : Covers observe W R) :
    (¬ Covers observe (without W i) R) ↔ PrivatePair observe W R i := by
  classical
  constructor
  · intro hfail
    apply Classical.byContradiction
    intro hprivate
    apply hfail
    intro p hp
    apply Classical.byContradiction
    intro hnone
    obtain ⟨j, hj, hsep⟩ := hcover p hp
    have hji : j = i := by
      apply Classical.byContradiction
      intro hne
      exact hnone ⟨j, by simp [without, hj, hne], hsep⟩
    subst j
    apply hprivate
    refine ⟨p, hp, hsep, ?_⟩
    intro j hj hne
    apply Classical.byContradiction
    intro hdiff
    exact hnone ⟨j, by simp [without, hj, hne], hdiff⟩
  · rintro ⟨p, hp, _, hothers⟩ h
    obtain ⟨j, hj, hdiff⟩ := h p hp
    have hm : j ∈ W ∧ j ≠ i := by simpa [without] using hj
    exact hdiff (hothers j hm.1 hm.2)

theorem deletion_minimal_iff_private {B I : Type} {Y : I → Type} [DecidableEq I]
    (observe : (i : I) → B → Y i) (W : List I) (R : List (B × B)) :
    (Covers observe W R ∧ ∀ i ∈ W, ¬ Covers observe (without W i) R) ↔
    (Covers observe W R ∧ ∀ i ∈ W, PrivatePair observe W R i) := by
  constructor
  · rintro ⟨hc, hm⟩
    exact ⟨hc, fun i hi => (deletion_failure_iff_private observe W R i hc).mp (hm i hi)⟩
  · rintro ⟨hc, hm⟩
    exact ⟨hc, fun i hi => (deletion_failure_iff_private observe W R i hc).mpr (hm i hi)⟩

-- F5-P3: R must enumerate exactly target-disagreeing branch pairs.
theorem target_identification_iff_coverage {B I T : Type} {Y : I → Type}
    (observe : (i : I) → B → Y i) (target : B → T)
    (W : List I) (R : List (B × B))
    (hR : ∀ b c, (b,c) ∈ R ↔ target b ≠ target c) :
    Covers observe W R ↔
      ∀ b c, (∀ i ∈ W, observe i b = observe i c) → target b = target c := by
  classical
  constructor
  · intro hc b c hsame
    apply Classical.byContradiction
    intro hne
    obtain ⟨i, hi, hdiff⟩ := hc (b,c) ((hR b c).mpr hne)
    exact hdiff (hsame i hi)
  · intro h p hp
    apply Classical.byContradiction
    intro hnone
    have hsame : ∀ i ∈ W, observe i p.1 = observe i p.2 := by
      intro i hi
      apply Classical.byContradiction
      intro hdiff
      exact hnone ⟨i, hi, hdiff⟩
    exact ((hR p.1 p.2).mp hp) (h p.1 p.2 hsame)

-- Concrete asymmetric test: anchor 0 is distinguished from 1 and 2,
-- but 1 and 2 cannot be distinguished from each other.
def anchorObs (_ : Unit) (b : Nat) : Bool := decide (b = 0)

theorem anchor_not_pairwise_control :
    QSD.EpochI.unseparatedImpostors (obligations anchorObs [()])
      (rivals [(0,1),(0,2)]) = [] ∧
    QSD.EpochI.unseparatedImpostors (obligations anchorObs [()])
      (rivals [(0,1),(0,2),(1,2)]) = [some (1,2)] := by decide

theorem empty_and_diagonal_control :
    QSD.EpochI.unseparatedImpostors (obligations anchorObs [])
      (rivals [(0,1)]) = [some (0,1)] ∧
    QSD.EpochI.unseparatedImpostors (obligations anchorObs [()])
      (rivals [(1,1)]) = [some (1,1)] ∧
    QSD.EpochI.unseparatedImpostors (obligations anchorObs [])
      (rivals []) = [] := by decide

-- Two witness IDs can have extensionally equal functions. Removing just one
-- cannot lose pair coverage; preserve IDs rather than deduplicating functions.
def duplicateObs (_ : Bool) (b : Bool) : Bool := b

theorem duplicate_witness_control :
    QSD.EpochI.unseparatedImpostors (obligations duplicateObs [true,false])
      (rivals [(true,false)]) = [] ∧
    QSD.EpochI.unseparatedImpostors (obligations duplicateObs
      (without [true,false] true)) (rivals [(true,false)]) = [] := by decide

end RI.QSDWitness

#print axioms RI.QSDWitness.reference_sound
#print axioms RI.QSDWitness.coverage_iff_relative_complete
#print axioms RI.QSDWitness.coverage_iff_residue_empty
#print axioms RI.QSDWitness.residue_pair_iff
#print axioms RI.QSDWitness.deletion_failure_iff_private
#print axioms RI.QSDWitness.deletion_minimal_iff_private
#print axioms RI.QSDWitness.target_identification_iff_coverage
#print axioms RI.QSDWitness.anchor_not_pairwise_control
#print axioms RI.QSDWitness.empty_and_diagonal_control
#print axioms RI.QSDWitness.duplicate_witness_control
#eval "QSD_T2_R2_CONSUMER_COMPLETE"
