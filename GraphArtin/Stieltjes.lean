import Mathlib

namespace RFT.GraphArtin

/--
A nonzero root of 3 r^2 - lam r + 1 = 0 maps to the adjacency spectral
parameter lam under r ↦ 3r + r⁻¹.
-/
theorem quadraticRoot_map (r lam : ℂ) (hr : r ≠ 0)
    (hroot : 3 * r ^ 2 - lam * r + 1 = 0) :
    3 * r + r⁻¹ = lam := by
  have hfactor :
      3 * r + r⁻¹ - lam = (3 * r ^ 2 - lam * r + 1) / r := by
    field_simp [hr]
    ring
  have hzero : 3 * r + r⁻¹ - lam = 0 := by
    rw [hfactor, hroot]
    simp
  exact sub_eq_zero.mp hzero

/--
The symmetric resolvent of two numbers with sum lam/3 and product 1/3
reduces to a single quadratic denominator.
-/
theorem symmetricRootResolvent_to_kernel
    (z lam r₁ r₂ : ℂ)
    (hsum : r₁ + r₂ = lam / 3)
    (hprod : r₁ * r₂ = 1 / 3)
    (hz₁ : z - r₁ ≠ 0) (hz₂ : z - r₂ ≠ 0) :
    ((z - r₁)⁻¹ + (z - r₂)⁻¹) / 2 =
      (z - lam / 6) / (z ^ 2 - z * lam / 3 + 1 / 3) := by
  have hproduct :
      (z - r₁) * (z - r₂) =
        z ^ 2 - z * lam / 3 + 1 / 3 := by
    calc
      (z - r₁) * (z - r₂) =
          z ^ 2 - z * (r₁ + r₂) + r₁ * r₂ := by ring
      _ = z ^ 2 - z * lam / 3 + 1 / 3 := by
        rw [hsum, hprod]
        ring
  have hnum : (z - r₁) + (z - r₂) = 2 * (z - lam / 6) := by
    calc
      (z - r₁) + (z - r₂) = 2 * z - (r₁ + r₂) := by ring
      _ = 2 * z - lam / 3 := by rw [hsum]
      _ = 2 * (z - lam / 6) := by ring
  have hquad : z ^ 2 - z * lam / 3 + 1 / 3 ≠ 0 := by
    rw [← hproduct]
    exact mul_ne_zero hz₁ hz₂
  calc
    ((z - r₁)⁻¹ + (z - r₂)⁻¹) / 2 =
        ((z - r₁) + (z - r₂)) /
          (2 * ((z - r₁) * (z - r₂))) := by
            field_simp [hz₁, hz₂]
            <;> ring
    _ = (z - lam / 6) /
          (z ^ 2 - z * lam / 3 + 1 / 3) := by
            rw [hnum, hproduct]
            field_simp [hquad]

/--
Rational Stieltjes-kernel substitution used for the quadratic-root
push-forward. This is a pointwise algebraic identity; no measure-integral
interchange is asserted here.
-/
theorem stieltjesKernel_substitution
    (z lam : ℂ) (hz : z ≠ 0)
    (hden : 3 * z + z⁻¹ - lam ≠ 0) :
    (z - lam / 6) / (z ^ 2 - z * lam / 3 + 1 / 3) =
      1 / (2 * z) +
        (3 - (z⁻¹) ^ 2) / 2 * (3 * z + z⁻¹ - lam)⁻¹ := by
  have hfactor :
      3 * z + z⁻¹ - lam =
        3 * z⁻¹ * (z ^ 2 - z * lam / 3 + 1 / 3) := by
    field_simp [hz]
    ring
  have hquad : z ^ 2 - z * lam / 3 + 1 / 3 ≠ 0 := by
    intro h
    apply hden
    rw [hfactor, h]
    simp
  have hinv :
      (3 * z⁻¹ * (z ^ 2 - z * lam / 3 + 1 / 3))⁻¹ =
        z / (3 * (z ^ 2 - z * lam / 3 + 1 / 3)) := by
    field_simp [hz, hquad]
  have hdenPoly :
      1 - z * lam + z ^ 2 * 3 ≠ 0 := by
    have hfactorPoly :
        1 - z * lam + z ^ 2 * 3 =
          3 * (z ^ 2 - z * lam / 3 + 1 / 3) := by
      ring
    rw [hfactorPoly]
    exact mul_ne_zero (by norm_num) hquad
  have hdenPolyInv :
      (1 - z * lam + z ^ 2 * 3) *
          (1 - z * lam + z ^ 2 * 3)⁻¹ = 1 :=
    mul_inv_cancel₀ hdenPoly
  rw [hfactor, hinv]
  field_simp [hz, hquad]
  ring_nf
  linear_combination 6 * hdenPolyInv

/-- Full pointwise quadratic-root Stieltjes identity. -/
theorem symmetricRootStieltjes_identity
    (z lam r₁ r₂ : ℂ)
    (hsum : r₁ + r₂ = lam / 3)
    (hprod : r₁ * r₂ = 1 / 3)
    (hz : z ≠ 0)
    (hz₁ : z - r₁ ≠ 0) (hz₂ : z - r₂ ≠ 0)
    (hden : 3 * z + z⁻¹ - lam ≠ 0) :
    ((z - r₁)⁻¹ + (z - r₂)⁻¹) / 2 =
      1 / (2 * z) +
        (3 - (z⁻¹) ^ 2) / 2 * (3 * z + z⁻¹ - lam)⁻¹ := by
  rw [symmetricRootResolvent_to_kernel z lam r₁ r₂ hsum hprod hz₁ hz₂]
  exact stieltjesKernel_substitution z lam hz hden

end RFT.GraphArtin
