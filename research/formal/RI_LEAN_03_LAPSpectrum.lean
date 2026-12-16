import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

/-! Scalar spectral algebra for LAP-8–10, not a source-matrix or dynamics proof. -/
set_option autoImplicit false
namespace RILAPSpectrum

def potential (a b c : ℝ) : ℝ := a*b+a*c+b*c
def response (a b c : ℝ) : ℝ × ℝ × ℝ :=
  (a*(b+c), b*(a+c), c*(a+b))

private theorem gap_min (a b c : ℝ) (ha : 0 ≤ a)
    (hab : a ≤ b) (hac : a ≤ c) :
    0 ≤ (a+b+c)^3-27*a*b*c ∧
    ((a+b+c)^3-27*a*b*c = 0 ↔ a=b ∧ a=c) := by
  have hd : 0 ≤ b-a := sub_nonneg.mpr hab
  have he : 0 ≤ c-a := sub_nonneg.mpr hac
  have hq : 0 ≤ (b-a)^2-(b-a)*(c-a)+(c-a)^2 := by
    nlinarith [sq_nonneg ((b-a)-(c-a)), sq_nonneg (b-a), sq_nonneg (c-a)]
  have hmul := mul_nonneg (show 0 ≤ 9*a by positivity) hq
  have hsum : 0 ≤ (b-a)+(c-a) := add_nonneg hd he
  have hcube := pow_nonneg hsum 3
  have hid : (a+b+c)^3-27*a*b*c =
      9*a*((b-a)^2-(b-a)*(c-a)+(c-a)^2)+((b-a)+(c-a))^3 := by ring
  constructor
  · rw [hid]
    exact add_nonneg hmul hcube
  · constructor
    · intro h
      rw [hid] at h
      have hz : ((b-a)+(c-a))^3 = 0 := by linarith
      have hz' : (b-a)+(c-a) = 0 := by
        by_contra hn
        exact (pow_ne_zero 3 hn) hz
      constructor <;> linarith
    · rintro ⟨h1,h2⟩
      rw [← h1, ← h2]
      ring

theorem cubic_gap (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    0 ≤ (a+b+c)^3-27*a*b*c ∧
    ((a+b+c)^3-27*a*b*c = 0 ↔ a=b ∧ a=c) := by
  by_cases hab : a ≤ b
  · by_cases hac : a ≤ c
    · exact gap_min a b c ha hab hac
    · have h := gap_min c a b hc (le_of_not_ge hac)
        (le_trans (le_of_not_ge hac) hab)
      have hid : (a+b+c)^3-27*a*b*c = (c+a+b)^3-27*c*a*b := by ring
      rw [hid]
      exact ⟨h.1, h.2.trans ⟨fun ⟨x,y⟩ => ⟨x.symm.trans y,x.symm⟩,
        fun ⟨x,y⟩ => ⟨y.symm,y.symm.trans x⟩⟩⟩
  · have hba := le_of_not_ge hab
    by_cases hbc : b ≤ c
    · have h := gap_min b a c hb hba hbc
      have hid : (a+b+c)^3-27*a*b*c = (b+a+c)^3-27*b*a*c := by ring
      rw [hid]
      exact ⟨h.1, h.2.trans ⟨fun ⟨x,y⟩ => ⟨x.symm,x.symm.trans y⟩,
        fun ⟨x,y⟩ => ⟨x.symm,x.symm.trans y⟩⟩⟩
    · have hcb := le_of_not_ge hbc
      have h := gap_min c a b hc (le_trans hcb hba) hcb
      have hid : (a+b+c)^3-27*a*b*c = (c+a+b)^3-27*c*a*b := by ring
      rw [hid]
      exact ⟨h.1, h.2.trans ⟨fun ⟨x,y⟩ => ⟨x.symm.trans y,x.symm⟩,
        fun ⟨x,y⟩ => ⟨y.symm,y.symm.trans x⟩⟩⟩

private theorem cube_injective_nonneg (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : x^3 = y^3) : x = y := by
  have hf : (x-y)*(x^2+x*y+y^2)=0 := by nlinarith only [h]
  rcases mul_eq_zero.mp hf with hz | hz
  · linarith
  · have hm := mul_nonneg hx hy
    have hx2 : x^2=0 := by nlinarith [sq_nonneg y]
    have hy2 : y^2=0 := by nlinarith [sq_nonneg x]
    have hx0 : x=0 := by
      by_contra hne
      exact pow_ne_zero 2 hne hx2
    have hy0 : y=0 := by
      by_contra hne
      exact pow_ne_zero 2 hne hy2
    rw [hx0,hy0]

theorem protected_minimum (a b c m : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hm : 0 < m) (hp : m^3=a*b*c) :
    3*m^2 ≤ potential a b c := by
  have h := (cubic_gap (a*b) (a*c) (b*c) (by positivity) (by positivity) (by positivity)).1
  have hprod : (a*b)*(a*c)*(b*c)=m^6 := by
    calc
      (a*b)*(a*c)*(b*c) = (a*b*c)^2 := by ring
      _ = m^6 := by rw [← hp]; ring
  have hcube : (3*m^2)^3 ≤ (potential a b c)^3 := by
    unfold potential
    have hmul : 27*(a*b)*(a*c)*(b*c)=27*m^6 := by
      calc
        27*(a*b)*(a*c)*(b*c) = 27*((a*b)*(a*c)*(b*c)) := by ring
        _ = 27*m^6 := by rw [hprod]
    rw [hmul] at h
    nlinarith only [h]
  by_contra hn
  have hlt : potential a b c < 3*m^2 := lt_of_not_ge hn
  have hv : 0 ≤ potential a b c := by unfold potential; positivity
  have hpos : 0 < (3*m^2-potential a b c) *
      ((3*m^2)^2+(3*m^2)*potential a b c+(potential a b c)^2) := by
    apply mul_pos (sub_pos.mpr hlt)
    positivity
  nlinarith only [hpos,hcube]

theorem protected_equality (a b c m : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hm : 0 < m) (hp : m^3=a*b*c) :
    potential a b c=3*m^2 ↔ a=m ∧ b=m ∧ c=m := by
  constructor
  · intro h
    have hprod : (a*b)*(a*c)*(b*c)=m^6 := by
      calc
        (a*b)*(a*c)*(b*c) = (a*b*c)^2 := by ring
        _ = m^6 := by rw [← hp]; ring
    have hz : (a*b+a*c+b*c)^3-27*(a*b)*(a*c)*(b*c)=0 := by
      have he : a*b+a*c+b*c=3*m^2 := h
      rw [he]
      have hmul : 27*(a*b)*(a*c)*(b*c)=27*m^6 := by
        calc
          27*(a*b)*(a*c)*(b*c) = 27*((a*b)*(a*c)*(b*c)) := by ring
          _ = 27*m^6 := by rw [hprod]
      rw [hmul]
      ring
    obtain ⟨h1,h2⟩ :=
      (cubic_gap (a*b) (a*c) (b*c) (by positivity) (by positivity) (by positivity)).2.mp hz
    have hbc : b=c := by
      have hzero : a*(b-c)=0 := by nlinarith only [h1]
      exact sub_eq_zero.mp ((mul_eq_zero.mp hzero).resolve_left (ne_of_gt ha))
    have hac : a=c := by
      have hzero : b*(a-c)=0 := by nlinarith only [h2]
      exact sub_eq_zero.mp ((mul_eq_zero.mp hzero).resolve_left (ne_of_gt hb))
    have hcm : c=m := by
      apply cube_injective_nonneg c m hc.le hm.le
      rw [hac,hbc] at hp
      nlinarith only [hp]
    exact ⟨hac.trans hcm,hbc.trans hcm,hcm⟩
  · rintro ⟨rfl,rfl,rfl⟩
    unfold potential
    ring

theorem zero_potential_rank_control (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) :
    potential a b c=0 ↔ a*b=0 ∧ a*c=0 ∧ b*c=0 := by
  unfold potential
  constructor
  · intro h
    have h1 := mul_nonneg ha hb
    have h2 := mul_nonneg ha hc
    have h3 := mul_nonneg hb hc
    exact ⟨by linarith,by linarith,by linarith⟩
  · rintro ⟨h1,h2,h3⟩
    rw [h1,h2,h3]
    norm_num

theorem response_trace (a b c : ℝ) :
    (response a b c).1 + (response a b c).2.1 + (response a b c).2.2 =
      2*potential a b c := by
  unfold response potential
  ring

theorem pair_products (a b c : ℝ) :
    (potential a b c-(response a b c).1 = b*c) ∧
    (potential a b c-(response a b c).2.1 = a*c) ∧
    (potential a b c-(response a b c).2.2 = a*b) := by
  unfold potential response
  constructor
  · ring
  constructor <;> ring

theorem product_of_pairs (a b c : ℝ) :
    (b*c)*(a*c)*(a*b)=(a*b*c)^2 := by ring

theorem reconstruct (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    a*b*c/(b*c)=a ∧ a*b*c/(a*c)=b ∧ a*b*c/(a*b)=c := by
  have hn1 : b*c ≠ 0 := ne_of_gt (by positivity)
  have hn2 : a*c ≠ 0 := ne_of_gt (by positivity)
  have hn3 : a*b ≠ 0 := ne_of_gt (by positivity)
  constructor
  · apply (div_eq_iff hn1).2
    ring
  constructor
  · apply (div_eq_iff hn2).2
    ring
  · apply (div_eq_iff hn3).2
    ring

theorem positive_response_injective (a b c x y z : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (hr : response a b c=response x y z) : a=x ∧ b=y ∧ c=z := by
  have ht1 := response_trace a b c
  have ht2 := response_trace x y z
  rw [hr] at ht1
  have hp : potential a b c=potential x y z := by linarith
  obtain ⟨h1,h2,h3⟩ := pair_products a b c
  obtain ⟨g1,g2,g3⟩ := pair_products x y z
  rw [hp,hr] at h1 h2 h3
  have p1 : b*c=y*z := h1.symm.trans g1
  have p2 : a*c=x*z := h2.symm.trans g2
  have p3 : a*b=x*y := h3.symm.trans g3
  have hp2 : (a*b*c)^2=(x*y*z)^2 := by
    rw [← product_of_pairs a b c,← product_of_pairs x y z,p1,p2,p3]
  have hp0 : a*b*c=x*y*z := by
    have he : (a*b*c-x*y*z)*(a*b*c+x*y*z)=0 := by nlinarith only [hp2]
    rcases mul_eq_zero.mp he with h | h
    · exact sub_eq_zero.mp h
    · have hpos : 0 < a*b*c+x*y*z := by positivity
      linarith
  obtain ⟨u1,u2,u3⟩ := reconstruct a b c ha hb hc
  obtain ⟨v1,v2,v3⟩ := reconstruct x y z hx hy hz
  rw [hp0,p1] at u1
  rw [hp0,p2] at u2
  rw [hp0,p3] at u3
  exact ⟨u1.symm.trans v1,u2.symm.trans v2,u3.symm.trans v3⟩

theorem rank_two_collision :
    response 4 (1/4) 0=response 1 1 0 ∧ (4:ℝ)≠1 := by
  norm_num [response]

theorem protected_product_not_response :
    (4:ℝ)*1*(1/4)=1*1*1 ∧
    potential 4 1 (1/4)=21/4 ∧ potential 1 1 1=3 ∧
    response 4 1 (1/4)≠response 1 1 1 := by
  norm_num [response,potential]

#print axioms cubic_gap
#print axioms protected_minimum
#print axioms protected_equality
#print axioms zero_potential_rank_control
#print axioms response_trace
#print axioms pair_products
#print axioms product_of_pairs
#print axioms reconstruct
#print axioms positive_response_injective
#print axioms rank_two_collision
#print axioms protected_product_not_response
end RILAPSpectrum
