import Mathlib

namespace RFT.GraphArtin

/--
The exact boundary-state recurrence for the weighted simple four-cycle sum,
indexed by the number of refinements after the first graph.
The base value is -2/27 and each refinement obeys T_(m+1) = 3 T_m + 10/81.
-/
def weightedFourCycleSumByIndex : Nat → ℚ
  | 0 => -(2 : ℚ) / 27
  | k + 1 => 3 * weightedFourCycleSumByIndex k + 10 / 81

/-- The weighted four-cycle sum at Sierpiński level m (m ≥ 1). -/
def weightedFourCycleSum (m : Nat) : ℚ :=
  weightedFourCycleSumByIndex (m - 1)

/-- Closed form obtained from the exact base value and refinement recurrence. -/
theorem weightedFourCycleSumByIndex_closed (k : Nat) :
    weightedFourCycleSumByIndex k =
      -(((3 : ℚ) ^ k + 5) / 81) := by
  induction k with
  | zero =>
      norm_num [weightedFourCycleSumByIndex]
  | succ k ih =>
      simp only [weightedFourCycleSumByIndex]
      rw [ih, pow_succ]
      ring

/-- Exact all-level formula for the weighted four-cycle sum. -/
theorem weightedFourCycleSum_closed (m : Nat) :
    weightedFourCycleSum m =
      -(((3 : ℚ) ^ (m - 1) + 5) / 81) := by
  exact weightedFourCycleSumByIndex_closed (m - 1)

/-- The weighted four-cycle sum satisfies the exact refinement recurrence. -/
theorem weightedFourCycleSum_recurrence (m : Nat) (hm : 1 ≤ m) :
    weightedFourCycleSum (m + 1) =
      3 * weightedFourCycleSum m + 10 / 81 := by
  change weightedFourCycleSumByIndex ((m + 1) - 1) =
    3 * weightedFourCycleSumByIndex (m - 1) + 10 / 81
  rw [show (m + 1) - 1 = (m - 1) + 1 by omega]
  rfl

/-- The finite-level Q8/C4 fourth-moment separation, expressed via the cycle sum. -/
def q8C4FourthMomentDifference (m : Nat) : ℚ :=
  8 * weightedFourCycleSum m /
    (3 * ((3 : ℚ) ^ m + 1))

/-- Exact closed form for the finite-level fourth-moment difference. -/
theorem q8C4FourthMomentDifference_closed (m : Nat) :
    q8C4FourthMomentDifference m =
      -8 * ((3 : ℚ) ^ (m - 1) + 5) /
        (243 * ((3 : ℚ) ^ m + 1)) := by
  have hden₁ : (3 : ℚ) * ((3 : ℚ) ^ m + 1) ≠ 0 := by
    positivity
  have hden₂ : (243 : ℚ) * ((3 : ℚ) ^ m + 1) ≠ 0 := by
    positivity
  unfold q8C4FourthMomentDifference
  rw [weightedFourCycleSum_closed]
  field_simp [hden₁, hden₂]
  ring

end RFT.GraphArtin
