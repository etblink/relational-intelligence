import RI_LEAN_06_Coverage

set_option autoImplicit false

namespace RICoverageConsumer

open RICoverage

abbrev Coeff := Fin 3 → ℚ
abbrev Old := Fin 2 → ℚ

theorem expansion_consumer (M : Coeff →ₗ[ℚ] Old)
    (L : ℚ →ₗ[ℚ] Coeff) (C : Coeff →ₗ[ℚ] ℚ)
    (hL : ∀ v, M v = 0 ↔ ∃ b, L b = v)
    (a : Coeff) (z : ℚ) :
    (∃ c, M c = M a ∧ C c = z) ↔
      z - C a ∈ LinearMap.range (C.comp L) :=
  expansion_iff M L C hL a (M a) z rfl

theorem withdrawal_consumer (M : Coeff →ₗ[ℚ] Old)
    (L : ℚ →ₗ[ℚ] Coeff) (P : Coeff →ₗ[ℚ] ℚ)
    (hL : ∀ v, M v = 0 ↔ ∃ b, L b = v)
    (a : Coeff) :
    (∃ c, M c = M a ∧ P c = 0) ↔
      P a ∈ LinearMap.range (P.comp L) :=
  withdrawal_iff M L P hL a (M a) rfl

#print axioms expansion_consumer
#print axioms withdrawal_consumer

end RICoverageConsumer
