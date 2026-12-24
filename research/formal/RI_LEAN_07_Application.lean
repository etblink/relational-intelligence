import RI_LEAN_07_Integral

set_option autoImplicit false
noncomputable section
namespace RIIntegralConsumer
open MeasureTheory Real MvPolynomial RIIntegral
open FCP.BFSSFixed52GaussianVolume FCP.BFSSFixed52WeightedMoments
open scoped Matrix

def integralOf (f : Poly) : ℝ := ∫ x : Index → ℝ, eval x f * exp (-(x ⬝ᵥ x))

theorem integral_transfer (p q r y z : ℕ) :
    integralOf (mon p q (r+1) 1 y z) = integralOf (mon p q r 0 (y+1) (z+1)) := by
  unfold integralOf
  rw [polynomial_moment, polynomial_moment, transfer]

theorem triangle : integralOf (G 2 2 * G 0 1 * G 0 2 * G 1 2) =
    integralOf (G 0 2 ^ 2 * G 1 2 ^ 2) := by
  simpa [mon] using integral_transfer 0 0 0 1 1

end RIIntegralConsumer
end

#print axioms RIIntegralConsumer.integral_transfer
#print axioms RIIntegralConsumer.triangle
