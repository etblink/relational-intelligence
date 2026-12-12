/-
M1D: native finite witness coverage, deletion-minimality and target factorization.
Source: RI F5-P2/P3 and L1_PROOF_DOSSIER P-INQUIRY/P-EPI.
No donor imports. Witness IDs have potentially heterogeneous output types.
Coverage treats pair and witness lists by membership, not multiplicity.
-/
import Std
set_option warningAsError true
namespace RI.NativeSCC

section
variable {B I : Type} {Y : I → Type}
variable (observe : (i : I) → B → Y i) (W : List I)

def Same (b c : B) : Prop :=
  ∀ i ∈ W, observe i b = observe i c

theorem same_refl (b : B) : Same observe W b b := fun _ _ => rfl
theorem same_symm {b c : B} (h : Same observe W b c) : Same observe W c b :=
  fun i hi => (h i hi).symm
theorem same_trans {b c d : B} (h : Same observe W b c) (g : Same observe W c d) :
    Same observe W b d := fun i hi => (h i hi).trans (g i hi)

def Covers (R : List (B × B)) : Prop :=
  ∀ p ∈ R, ∃ i ∈ W, observe i p.1 ≠ observe i p.2

def residue [∀ i, DecidableEq (Y i)] (R : List (B × B)) : List (B × B) :=
  R.filter fun p => W.all fun i => decide (observe i p.1 = observe i p.2)

theorem residue_exact [∀ i, DecidableEq (Y i)] (R : List (B × B)) (p : B × B) :
    p ∈ residue observe W R ↔ p ∈ R ∧ Same observe W p.1 p.2 := by
  simp only [residue, List.mem_filter, List.all_eq_true, decide_eq_true_eq, Same]

theorem covers_iff_empty [∀ i, DecidableEq (Y i)] (R : List (B × B)) :
    Covers observe W R ↔ residue observe W R = [] := by
  constructor
  · intro hc
    cases hr : residue observe W R with
    | nil => rfl
    | cons p ps =>
      have hm : p ∈ residue observe W R := by rw [hr]; simp
      obtain ⟨hp, hs⟩ := (residue_exact observe W R p).mp hm
      obtain ⟨i, hi, hd⟩ := hc p hp
      exact False.elim (hd (hs i hi))
  · intro he p hp
    classical
    apply Classical.byContradiction
    intro hn
    have hs : Same observe W p.1 p.2 := by
      intro i hi
      apply Classical.byContradiction
      intro hd
      exact hn ⟨i, hi, hd⟩
    have hm := (residue_exact observe W R p).mpr ⟨hp, hs⟩
    rw [he] at hm
    exact List.not_mem_nil hm

/-- Coverage is independent of pair orientation, provided every pair has a
    representative in the other list in one of the two orientations. -/
theorem covers_transport_pairs (R Q : List (B × B))
    (hRQ : ∀ p ∈ R, p ∈ Q ∨ (p.2,p.1) ∈ Q)
    (hQR : ∀ p ∈ Q, p ∈ R ∨ (p.2,p.1) ∈ R) :
    Covers observe W R ↔ Covers observe W Q := by
  constructor
  · intro hc p hp
    rcases hQR p hp with h | h
    · exact hc p h
    · obtain ⟨i, hi, hd⟩ := hc (p.2,p.1) h
      exact ⟨i, hi, fun he => hd he.symm⟩
  · intro hc p hp
    rcases hRQ p hp with h | h
    · exact hc p h
    · obtain ⟨i, hi, hd⟩ := hc (p.2,p.1) h
      exact ⟨i, hi, fun he => hd he.symm⟩

def without [DecidableEq I] (i : I) : List I :=
  W.filter fun j => decide (j ≠ i)

def PrivatePair (R : List (B × B)) (i : I) : Prop :=
  ∃ p ∈ R, observe i p.1 ≠ observe i p.2 ∧
    ∀ j ∈ W, j ≠ i → observe j p.1 = observe j p.2

theorem deletion_failure_iff_private [DecidableEq I] (R : List (B × B))
    (i : I) (hc : Covers observe W R) :
    (¬ Covers observe (without W i) R) ↔ PrivatePair observe W R i := by
  classical
  constructor
  · intro hf
    apply Classical.byContradiction
    intro hn
    apply hf
    intro p hp
    apply Classical.byContradiction
    intro hnone
    obtain ⟨j, hj, hd⟩ := hc p hp
    have he : j = i := by
      apply Classical.byContradiction
      intro hne
      exact hnone ⟨j, by simp [without, hj, hne], hd⟩
    subst j
    apply hn
    refine ⟨p, hp, hd, ?_⟩
    intro j hj hne
    apply Classical.byContradiction
    intro hdj
    exact hnone ⟨j, by simp [without, hj, hne], hdj⟩
  · rintro ⟨p, hp, _, ho⟩ hc'
    obtain ⟨j, hj, hd⟩ := hc' p hp
    have hm : j ∈ W ∧ j ≠ i := by simpa [without] using hj
    exact hd (ho j hm.1 hm.2)

theorem deletion_minimal_iff_private [DecidableEq I] (R : List (B × B)) :
    (Covers observe W R ∧ ∀ i ∈ W, ¬ Covers observe (without W i) R) ↔
    (Covers observe W R ∧ ∀ i ∈ W, PrivatePair observe W R i) := by
  constructor
  · rintro ⟨hc, hm⟩
    exact ⟨hc, fun i hi => (deletion_failure_iff_private observe W R i hc).mp (hm i hi)⟩
  · rintro ⟨hc, hm⟩
    exact ⟨hc, fun i hi => (deletion_failure_iff_private observe W R i hc).mpr (hm i hi)⟩

theorem target_iff_separates {T : Type} (target : B → T) :
    (∀ b c, Same observe W b c → target b = target c) ↔
    (∀ b c, target b ≠ target c → ∃ i ∈ W, observe i b ≠ observe i c) := by
  classical
  constructor
  · intro h b c hd
    apply Classical.byContradiction
    intro hn
    apply hd
    apply h b c
    intro i hi
    apply Classical.byContradiction
    intro hne
    exact hn ⟨i, hi, hne⟩
  · intro h b c hs
    apply Classical.byContradiction
    intro hd
    obtain ⟨i, hi, hne⟩ := h b c hd
    exact hne (hs i hi)

/-- One unordered representative per disagreement suffices, with no
    requirement to enumerate both orientations. No extra agreeing pairs. -/
theorem target_iff_coverage {T : Type} (target : B → T) (R : List (B × B))
    (sound : ∀ p ∈ R, target p.1 ≠ target p.2)
    (complete : ∀ b c, target b ≠ target c → (b,c) ∈ R ∨ (c,b) ∈ R) :
    (∀ b c, Same observe W b c → target b = target c) ↔ Covers observe W R := by
  rw [target_iff_separates observe W target]
  constructor
  · intro h p hp
    exact h p.1 p.2 (sound p hp)
  · intro hc b c hd
    rcases complete b c hd with hp | hp
    · exact hc (b,c) hp
    · obtain ⟨i, hi, hne⟩ := hc (c,b) hp
      exact ⟨i, hi, fun he => hne he.symm⟩
end

section
variable {H Z T Q : Type} (O : H → Z) (target : H → T)

/-- Factorization only on realized transcripts: no arbitrary value required
    outside the image, including an empty target type. -/
def Realized (O : H → Z) := {z : Z // ∃ h, O h = z}

theorem factorization_iff :
    (∀ a b, O a = O b → target a = target b) ↔
      ∃ d : Realized O → T, ∀ h, d ⟨O h, ⟨h,rfl⟩⟩ = target h := by
  classical
  constructor
  · intro h
    refine ⟨fun z => target (Classical.choose z.property), ?_⟩
    intro a
    apply h
    exact Classical.choose_spec (show ∃ x, O x = O a from ⟨a,rfl⟩)
  · rintro ⟨d, hd⟩ a b he
    have hz : (⟨O a, ⟨a,rfl⟩⟩ : Realized O) = ⟨O b, ⟨b,rfl⟩⟩ :=
      Subtype.ext he
    exact (hd a).symm.trans ((congrArg d hz).trans (hd b))

theorem indistinguishable_obstruction (a b : H) (he : O a = O b)
    (hd : target a ≠ target b) :
    ¬ ∃ predictor : Z → T, ∀ h, predictor (O h) = target h := by
  rintro ⟨f, hf⟩
  exact hd ((hf a).symm.trans ((congrArg f he).trans (hf b)))

def Possible (z : Z) (t : T) : Prop :=
  ∃ h, O h = z ∧ target h = t

def PossibleAfter (query : H → Q) (z : Z) (q : Q) (t : T) : Prop :=
  ∃ h, O h = z ∧ query h = q ∧ target h = t

theorem query_subset (query : H → Q) (z : Z) (q : Q) (t : T) :
    PossibleAfter O target query z q t → Possible O target z t := by
  rintro ⟨h, hz, _, ht⟩
  exact ⟨h,hz,ht⟩

theorem empty_fiber_not_identification (z : Z) (he : ¬ ∃ h, O h = z) :
    ¬ ∃ t, Possible O target z t ∧ ∀ t', Possible O target z t' → t' = t := by
  rintro ⟨_, ⟨h,hz,_⟩, _⟩
  exact he ⟨h,hz⟩
end

-- Controls: a smaller declared pair set can hide an unresolved disagreement.
def anchor (_ : Unit) (b : Nat) : Bool := decide (b = 0)

theorem missing_pair_control :
    residue anchor [()] [(0,1),(0,2)] = [] ∧
    residue anchor [()] [(0,1),(0,2),(1,2)] = [(1,2)] ∧
    Same anchor [()] 1 2 ∧ (1 : Nat) ≠ 2 := by
  refine ⟨by decide, by decide, ?_, by decide⟩
  intro i _
  cases i
  decide

theorem empty_diagonal_control :
    residue anchor [] [(0,1)] = [(0,1)] ∧
    residue anchor [()] [(1,1)] = [(1,1)] ∧
    residue anchor [] [] = [] := by decide

def dupObs (_ : Bool) (b : Bool) : Bool := b
theorem duplicate_control :
    residue dupObs [true,false] [(true,false)] = [] ∧
    residue dupObs (without [true,false] true) [(true,false)] = [] := by decide

-- Dependent codomains: Bool for one ID and Nat for the other.
def HetY (i : Bool) : Type := if i then Nat else Bool
instance (i : Bool) : DecidableEq (HetY i) := by
  cases i <;> simp [HetY] <;> infer_instance
def hetObs (i : Bool) (b : Bool × Nat) : HetY i :=
  match i with
  | false => b.1
  | true => b.2

theorem heterogeneous_control :
    residue hetObs [false,true] [((false,0),(true,0)),((false,0),(false,1))] = [] ∧
    residue hetObs [false] [((false,0),(true,0)),((false,0),(false,1))] =
      [((false,0),(false,1))] := by decide

-- Two deletion-minimal Boolean probes vs a single ternary probe:
-- use one codomain Fin 3, with binary probes taking only values 0,1.
def sizeObs (i : Fin 3) (b : Fin 3) : Fin 3 :=
  if i = 0 then (if b = 0 then 1 else 0)
  else if i = 1 then (if b = 2 then 1 else 0)
  else b
def pairs3 : List (Fin 3 × Fin 3) := [(0,1),(0,2),(1,2)]

theorem nonminimum_control :
    residue sizeObs [0,1] pairs3 = [] ∧
    residue sizeObs (without [0,1] 0) pairs3 ≠ [] ∧
    residue sizeObs (without [0,1] 1) pairs3 ≠ [] ∧
    residue sizeObs [2] pairs3 = [] ∧
    residue sizeObs (without [2] 2) pairs3 ≠ [] := by decide

-- F5 baseline mechanism example. Bool h selects x AND c or x.
def mechanism (h x c : Bool) : Bool := if h then x else x && c
theorem baseline_nonidentification_control :
    (∀ x, mechanism false x true = mechanism true x true) ∧
    mechanism false true false ≠ mechanism true true false := by
  refine ⟨?_, by decide⟩
  intro x
  cases x <;> decide

end RI.NativeSCC
