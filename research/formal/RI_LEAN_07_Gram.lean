import Std

set_option autoImplicit false

namespace RIGram

/-- Indices in order 00, 11, 22, 01, 02, 12.
    Intended for variance-one moments at any fixed column count. -/
abbrev Table := Nat → Nat → Nat → Nat → Nat → Nat → Nat

/-- The two off-diagonal pivot rules. The factor on each truncated
    subtraction is zero when the exponent to be decreased vanishes. -/
structure Pivots (J : Table) : Prop where
  edge01 : ∀ p q r i j k : Nat,
    J p q r (i + 1) j k =
      (2 * p) * J (p - 1) q r (i + 1) j k +
      (i * J p (q + 1) r (i - 1) j k + j * J p q r i (j - 1) (k + 1))
  edge02 : ∀ p q r i j k : Nat,
    J p q r i (j + 1) k =
      (2 * p) * J (p - 1) q r i (j + 1) k +
      (i * J p q r (i - 1) j (k + 1) + j * J p q (r + 1) i (j - 1) k)

/-- Transfer one diagonal factor when removing a single 01 edge.
    This is an identity of table entries under the two pivot hypotheses. -/
theorem forward {J : Table} (h : Pivots J) (p q r y z : Nat) :
    J p q (r + 1) 1 y z = J p q r 0 (y + 1) (z + 1) := by
  induction p with
  | zero =>
    have left := h.edge01 0 q (r + 1) 0 y z
    have right := h.edge02 0 q r 0 y (z + 1)
    simp at left right
    exact left.trans right.symm
  | succ p ih =>
    have left := h.edge01 (p + 1) q (r + 1) 0 y z
    have right := h.edge02 (p + 1) q r 0 y (z + 1)
    simp at left right
    rw [ih] at left
    exact left.trans right.symm

def powers (p q r i j k : Nat) : Nat × Nat × Nat :=
  (2 * p + i + j, 2 * q + i + k, 2 * r + j + k)

theorem radial (p q r y z : Nat) :
    powers p q (r + 1) 1 y z = powers p q r 0 (y + 1) (z + 1) := by
  unfold powers
  apply Prod.ext
  · change 2 * p + 1 + y = 2 * p + 0 + (y + 1)
    omega
  · apply Prod.ext
    · change 2 * q + 1 + z = 2 * q + 0 + (z + 1)
      omega
    · change 2 * (r + 1) + y + z = 2 * r + (y + 1) + (z + 1)
      omega

theorem degree (p q r y z : Nat) :
    p + q + (r + 1) + 1 + y + z = p + q + r + 0 + (y + 1) + (z + 1) := by
  omega

end RIGram

#print axioms RIGram.forward
#print axioms RIGram.radial
#print axioms RIGram.degree
