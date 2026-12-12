/-
M1D separately stated contract roots. Same author, not independent review.
-/
import M1D
set_option warningAsError true
namespace RI.M1DContract
open RI.NativeSCC

section
variable {B I : Type} {Y : I → Type}
variable (observe : (i : I) → B → Y i) (W : List I)

theorem observation_equivalence :
    (∀ b, Same observe W b b) ∧
    (∀ b c, Same observe W b c → Same observe W c b) ∧
    (∀ b c d, Same observe W b c → Same observe W c d → Same observe W b d) :=
  ⟨same_refl observe W, fun _ _ => same_symm observe W,
    fun _ _ _ => same_trans observe W⟩

theorem exact_residue [∀ i, DecidableEq (Y i)] (R : List (B × B)) (p : B × B) :
    p ∈ residue observe W R ↔
      p ∈ R ∧ ∀ i ∈ W, observe i p.1 = observe i p.2 :=
  residue_exact observe W R p

theorem empty_residue [∀ i, DecidableEq (Y i)] (R : List (B × B)) :
    (∀ p ∈ R, ∃ i ∈ W, observe i p.1 ≠ observe i p.2) ↔
      residue observe W R = [] :=
  covers_iff_empty observe W R

theorem unordered_coverage (R Q : List (B × B))
    (hRQ : ∀ p ∈ R, p ∈ Q ∨ (p.2,p.1) ∈ Q)
    (hQR : ∀ p ∈ Q, p ∈ R ∨ (p.2,p.1) ∈ R) :
    Covers observe W R ↔ Covers observe W Q :=
  covers_transport_pairs observe W R Q hRQ hQR

theorem private_pair [DecidableEq I] (R : List (B × B)) (i : I)
    (hc : Covers observe W R) :
    (¬ Covers observe (without W i) R) ↔
    ∃ p ∈ R, observe i p.1 ≠ observe i p.2 ∧
      ∀ j ∈ W, j ≠ i → observe j p.1 = observe j p.2 :=
  deletion_failure_iff_private observe W R i hc

theorem deletion_minimal [DecidableEq I] (R : List (B × B)) :
    (Covers observe W R ∧ ∀ i ∈ W, ¬ Covers observe (without W i) R) ↔
    (Covers observe W R ∧ ∀ i ∈ W, PrivatePair observe W R i) :=
  deletion_minimal_iff_private observe W R

theorem direct_identification {T : Type} (target : B → T) :
    (∀ b c, (∀ i ∈ W, observe i b = observe i c) → target b = target c) ↔
    (∀ b c, target b ≠ target c → ∃ i ∈ W, observe i b ≠ observe i c) :=
  target_iff_separates observe W target

theorem unordered_identification {T : Type} (target : B → T) (R : List (B × B))
    (sound : ∀ p ∈ R, target p.1 ≠ target p.2)
    (complete : ∀ b c, target b ≠ target c → (b,c) ∈ R ∨ (c,b) ∈ R) :
    (∀ b c, (∀ i ∈ W, observe i b = observe i c) → target b = target c) ↔
    Covers observe W R :=
  target_iff_coverage observe W target R sound complete
end

section
variable {H Z T Q : Type} (O : H → Z) (target : H → T)

theorem realized_factorization :
    (∀ a b, O a = O b → target a = target b) ↔
    ∃ d : {z : Z // ∃ h, O h = z} → T,
      ∀ h, d ⟨O h, ⟨h,rfl⟩⟩ = target h :=
  factorization_iff O target

theorem impossible_prediction (a b : H) (he : O a = O b)
    (hd : target a ≠ target b) :
    ¬ ∃ predictor : Z → T, ∀ h, predictor (O h) = target h :=
  indistinguishable_obstruction O target a b he hd

theorem query_cannot_expand (query : H → Q) (z : Z) (q : Q) (t : T) :
    (∃ h, O h = z ∧ query h = q ∧ target h = t) →
    ∃ h, O h = z ∧ target h = t :=
  query_subset O target query z q t

theorem empty_not_identified (z : Z) (he : ¬ ∃ h, O h = z) :
    ¬ ∃ t, Possible O target z t ∧ ∀ t', Possible O target z t' → t' = t :=
  empty_fiber_not_identification O target z he
end

theorem missing_pair :
    residue anchor [()] [(0,1),(0,2)] = [] ∧
    residue anchor [()] [(0,1),(0,2),(1,2)] = [(1,2)] ∧
    Same anchor [()] 1 2 ∧ (1 : Nat) ≠ 2 :=
  missing_pair_control

theorem empty_diagonal :
    residue anchor [] [(0,1)] = [(0,1)] ∧
    residue anchor [()] [(1,1)] = [(1,1)] ∧
    residue anchor [] [] = [] :=
  empty_diagonal_control

theorem duplicate_ids :
    residue dupObs [true,false] [(true,false)] = [] ∧
    residue dupObs (without [true,false] true) [(true,false)] = [] :=
  duplicate_control

theorem heterogeneous :
    residue hetObs [false,true] [((false,0),(true,0)),((false,0),(false,1))] = [] ∧
    residue hetObs [false] [((false,0),(true,0)),((false,0),(false,1))] =
      [((false,0),(false,1))] :=
  heterogeneous_control

theorem nonminimum :
    residue sizeObs [0,1] pairs3 = [] ∧
    residue sizeObs (without [0,1] 0) pairs3 ≠ [] ∧
    residue sizeObs (without [0,1] 1) pairs3 ≠ [] ∧
    residue sizeObs [2] pairs3 = [] ∧
    residue sizeObs (without [2] 2) pairs3 ≠ [] :=
  nonminimum_control

theorem baseline_obstruction :
    (∀ x, mechanism false x true = mechanism true x true) ∧
    mechanism false true false ≠ mechanism true true false :=
  baseline_nonidentification_control

end RI.M1DContract

#print axioms RI.M1DContract.observation_equivalence
#print axioms RI.M1DContract.exact_residue
#print axioms RI.M1DContract.empty_residue
#print axioms RI.M1DContract.unordered_coverage
#print axioms RI.M1DContract.private_pair
#print axioms RI.M1DContract.deletion_minimal
#print axioms RI.M1DContract.direct_identification
#print axioms RI.M1DContract.unordered_identification
#print axioms RI.M1DContract.realized_factorization
#print axioms RI.M1DContract.impossible_prediction
#print axioms RI.M1DContract.query_cannot_expand
#print axioms RI.M1DContract.empty_not_identified
#print axioms RI.M1DContract.missing_pair
#print axioms RI.M1DContract.empty_diagonal
#print axioms RI.M1DContract.duplicate_ids
#print axioms RI.M1DContract.heterogeneous
#print axioms RI.M1DContract.nonminimum
#print axioms RI.M1DContract.baseline_obstruction
#eval "M1D_CONTRACT_COMPLETE"
