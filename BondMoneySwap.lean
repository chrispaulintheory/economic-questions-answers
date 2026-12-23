import Std
set_option autoImplicit false

/-!
# Private-Sector Bond-for-Money Swap: Accounting Identity vs. Behavioral Rules

A standalone Lean 4 (`Std`-only) formalization analyzing what happens when the
public sector replaces `delta` units of private-sector government bonds `B`
with money `M` at equal par value (`M' = M + delta`, `B' = B - delta`).

## What this file proves — and what it does NOT prove

1. **Accounting identity (`swap_preserves_wealth`):** At the moment of a par
   swap, private financial wealth `M + B` is unchanged.
2. **Combined linear behavioral rule (`swap_spending_change` and `iff` cases):**
   Using exact `Int` arithmetic with positive scale `scale` (representing
   `cM / scale`, `cB / scale`, `cY / scale`, and bond interest rate `r / scale`),
   scaled spending is:

     `scale^2 * C = scale^2 * c0 + scale * cY * Y0 + cY * r * B + scale * cM * M + scale * cB * B`

   Under a par swap of size `delta > 0`, scaled spending changes by:

     `delta * (scale * (cM - cB) - cY * r)`

   Hence for `delta > 0`:
   - Spending **rises** iff `cY * r < scale * (cM - cB)`.
   - Spending is **unchanged** iff `scale * (cM - cB) = cY * r` (note: zero
     change does **not** require `cM = cB`; a positive liquidity effect and
     lost bond interest income can cancel).
   - Spending **falls** iff `scale * (cM - cB) < cY * r`.
3. **Three simpler rules as special cases:**
   - **Rule 1 (wealth + fixed income):** assumes `cM = cB` and `r = 0` → spending
     is unchanged.
   - **Rule 2 (larger spending effect from money than bonds, no interest loss):**
     assumes `cB < cM` and `r = 0` → spending strictly rises.
   - **Rule 3 (equal wealth effect, positive bond interest, zero interest on
     money):** assumes `cM = cB`, `0 < cY`, `0 < r` → spending strictly falls.

## Epistemic boundaries & caveats

- **Assumed, not estimated:** In each rule, the direction of spending follows
  directly from the assumed coefficients (`cM`, `cB`, `cY`, `r`). None of these
  proofs estimates those parameters or establishes which behavioral rule
  describes actual households and firms.
- **Direction is not inflation magnitude:** A positive change in nominal
  spending does *not* by itself imply high inflation; whether extra spending is
  inflationary depends on its magnitude, persistence, and available real
  capacity.
- **Institutional simplifications:** This model abstracts from market-value
  capital gains/losses on long-term bonds bought before maturity, yield-curve /
  portfolio-rebalancing effects from removing duration, and the distinction
  between interest-bearing bank reserves (as in QE) and zero-interest non-bank
  money.

Uses Lean 4 core (`Std`) only — zero Mathlib, zero `sorry`, zero custom axioms.
-/

namespace BondMoneySwap

/-! ## Part 1: Private Financial Portfolio & Par Swap Accounting -/

/-- Private-sector holdings of money `M` and government bonds `B` (in `Int` so
differences and negative changes never truncate). -/
structure Portfolio where
  money : Int
  bonds : Int

/-- Total private financial wealth `M + B`. -/
def Portfolio.wealth (s : Portfolio) : Int :=
  s.money + s.bonds

/-- Par swap of `delta` units of bonds for money: `M' = M + delta`,
`B' = B - delta`. -/
def swap (s : Portfolio) (delta : Int) : Portfolio where
  money := s.money + delta
  bonds := s.bonds - delta

/-- Accounting identity: a par swap of bonds for money leaves total private
financial wealth `M + B` unchanged. -/
theorem swap_preserves_wealth (s : Portfolio) (delta : Int) :
    (swap s delta).wealth = s.wealth := by
  unfold Portfolio.wealth swap
  dsimp only
  omega


/-! ## Part 2: Combined Linear Spending Rule (Exact Scaled `Int` Arithmetic) -/

/-- Assumed behavioral and rate parameters on a common positive integer scale
`scale > 0`, representing propensities `cM / scale`, `cB / scale`, `cY / scale`
and bond interest rate `r / scale` (with zero interest on money). -/
structure SpendingParams where
  scale : Int
  scale_pos : 0 < scale
  c0 : Int
  Y0 : Int
  cY : Int
  r : Int
  cM : Int
  cB : Int

/-- Scaled private spending `scale^2 * C`:
`scale^2 * c0 + scale * cY * Y0 + cY * r * B + scale * cM * M + scale * cB * B`.
Exact in `Int` with no division or truncation. -/
def scaledSpend (p : SpendingParams) (s : Portfolio) : Int :=
  p.scale * p.scale * p.c0 +
  p.scale * p.cY * p.Y0 +
  p.cY * p.r * s.bonds +
  p.scale * p.cM * s.money +
  p.scale * p.cB * s.bonds

/-- Scaled net spending effect per unit swapped:
`scale * (cM - cB) - cY * r`, corresponding to `(cM - cB)/scale - (cY/scale)*(r/scale)`. -/
def SpendingParams.netRate (p : SpendingParams) : Int :=
  p.scale * (p.cM - p.cB) - p.cY * p.r

/-- Exact spending change under a par swap of size `delta`:
`scaledSpend p (swap s delta) - scaledSpend p s = delta * p.netRate`. -/
theorem swap_spending_change (p : SpendingParams) (s : Portfolio) (delta : Int) :
    scaledSpend p (swap s delta) - scaledSpend p s = delta * p.netRate := by
  unfold scaledSpend swap SpendingParams.netRate
  have h1 : p.cY * p.r * (s.bonds - delta) = p.cY * p.r * s.bonds - p.cY * p.r * delta :=
    Int.mul_sub _ _ _
  have h2 : p.scale * p.cM * (s.money + delta) = p.scale * p.cM * s.money + p.scale * p.cM * delta :=
    Int.mul_add _ _ _
  have h3 : p.scale * p.cB * (s.bonds - delta) = p.scale * p.cB * s.bonds - p.scale * p.cB * delta :=
    Int.mul_sub _ _ _
  have h4 : delta * (p.scale * (p.cM - p.cB) - p.cY * p.r) =
      delta * (p.scale * (p.cM - p.cB)) - delta * (p.cY * p.r) :=
    Int.mul_sub _ _ _
  have h5 : p.scale * (p.cM - p.cB) = p.scale * p.cM - p.scale * p.cB :=
    Int.mul_sub _ _ _
  have h6 : delta * (p.scale * p.cM - p.scale * p.cB) =
      delta * (p.scale * p.cM) - delta * (p.scale * p.cB) :=
    Int.mul_sub _ _ _
  have hc1 : p.scale * p.cM * delta = delta * (p.scale * p.cM) := Int.mul_comm _ _
  have hc2 : p.scale * p.cB * delta = delta * (p.scale * p.cB) := Int.mul_comm _ _
  have hc3 : p.cY * p.r * delta = delta * (p.cY * p.r) := Int.mul_comm _ _
  rw [h1, h2, h3, h4, h5, h6, hc1, hc2, hc3]
  omega

/-- Helper: for `delta > 0`, `0 < delta * k ↔ 0 < k`. -/
private theorem pos_mul_pos_iff {delta k : Int} (hd : 0 < delta) :
    0 < delta * k ↔ 0 < k := by
  constructor
  · intro h
    by_cases hk : 0 < k
    · exact hk
    · have hle : k ≤ 0 := by omega
      have hnonpos : delta * k ≤ 0 := by
        have := Int.mul_le_mul_of_nonneg_left hle (by omega : (0 : Int) ≤ delta)
        simpa using this
      omega
  · intro hk
    exact Int.mul_pos hd hk

/-- Helper: for `delta > 0`, `delta * k < 0 ↔ k < 0`. -/
private theorem pos_mul_neg_iff {delta k : Int} (hd : 0 < delta) :
    delta * k < 0 ↔ k < 0 := by
  constructor
  · intro h
    by_cases hk : k < 0
    · exact hk
    · have hge : 0 ≤ k := by omega
      have hnonneg : 0 ≤ delta * k := Int.mul_nonneg (by omega) hge
      omega
  · intro hk
    have hpos : 0 < delta * (-k) := Int.mul_pos hd (by omega)
    have hneg : delta * (-k) = -(delta * k) := Int.mul_neg _ _
    omega

/-- Helper: for `delta > 0`, `delta * k = 0 ↔ k = 0`. -/
private theorem pos_mul_eq_zero_iff {delta k : Int} (hd : 0 < delta) :
    delta * k = 0 ↔ k = 0 := by
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with hd0 | hk0
    · omega
    · exact hk0
  · intro hk
    rw [hk, Int.mul_zero]

/-- Combined-rule rise case (`delta > 0`): spending strictly rises if and only
if the liquidity premium outweighs lost bond interest income
(`cY * r < scale * (cM - cB)`). -/
theorem spending_rises_iff (p : SpendingParams) (s : Portfolio) {delta : Int}
    (hd : 0 < delta) :
    scaledSpend p s < scaledSpend p (swap s delta) ↔
      p.cY * p.r < p.scale * (p.cM - p.cB) := by
  have hchg := swap_spending_change p s delta
  have hiff : 0 < delta * p.netRate ↔ 0 < p.netRate := pos_mul_pos_iff hd
  unfold SpendingParams.netRate at hchg hiff
  omega

/-- Combined-rule unchanged case (`delta > 0`): spending is unchanged if and
only if the liquidity premium exactly offsets lost bond interest income
(`scale * (cM - cB) = cY * r`). Zero change does *not* require `cM = cB`. -/
theorem spending_unchanged_iff (p : SpendingParams) (s : Portfolio) {delta : Int}
    (hd : 0 < delta) :
    scaledSpend p (swap s delta) = scaledSpend p s ↔
      p.scale * (p.cM - p.cB) = p.cY * p.r := by
  have hchg := swap_spending_change p s delta
  have hiff : delta * p.netRate = 0 ↔ p.netRate = 0 := pos_mul_eq_zero_iff hd
  unfold SpendingParams.netRate at hchg hiff
  omega

/-- Combined-rule fall case (`delta > 0`): spending strictly falls if and only
if lost bond interest income outweighs the liquidity premium
(`scale * (cM - cB) < cY * r`). -/
theorem spending_falls_iff (p : SpendingParams) (s : Portfolio) {delta : Int}
    (hd : 0 < delta) :
    scaledSpend p (swap s delta) < scaledSpend p s ↔
      p.scale * (p.cM - p.cB) < p.cY * p.r := by
  have hchg := swap_spending_change p s delta
  have hiff : delta * p.netRate < 0 ↔ p.netRate < 0 := pos_mul_neg_iff hd
  unfold SpendingParams.netRate at hchg hiff
  omega


/-! ## Part 3: Three Simpler Behavioral Rules as Special Cases -/

/-- **Rule 1 (wealth and fixed income):** assuming equal wealth propensities
(`cM = cB`) and fixed income with no bond-interest channel (`r = 0`), a par
swap leaves spending unchanged. (This outcome is built into the assumptions
`cM = cB` and `r = 0`.) -/
theorem rule1_wealth_and_fixed_income (p : SpendingParams) (s : Portfolio) {delta : Int}
    (hd : 0 < delta) (hEq : p.cM = p.cB) (hNoInt : p.r = 0) :
    scaledSpend p (swap s delta) = scaledSpend p s := by
  rw [spending_unchanged_iff p s hd, hEq, hNoInt]
  simp

/-- **Rule 2 (cash liquidity effect only):** assuming money has a strictly
larger spending propensity than bonds (`cB < cM`) and no bond-interest channel
(`r = 0`), a par swap of size `delta > 0` strictly raises spending. (This
outcome is built into `cB < cM` and `r = 0`; it does not establish high
inflation.) -/
theorem rule2_money_effect_larger (p : SpendingParams) (s : Portfolio) {delta : Int}
    (hd : 0 < delta) (hLiq : p.cB < p.cM) (hNoInt : p.r = 0) :
    scaledSpend p s < scaledSpend p (swap s delta) := by
  rw [spending_rises_iff p s hd, hNoInt, Int.mul_zero]
  exact Int.mul_pos p.scale_pos (by omega)

/-- **Rule 3 (lost bond interest income):** assuming equal wealth propensities
(`cM = cB`), positive MPC out of income (`0 < cY`), and positive bond interest
(`0 < r`) while money earns zero, a par swap of size `delta > 0` strictly
reduces spending. (This outcome is built into `cM = cB`, `0 < cY`, `0 < r`.) -/
theorem rule3_lost_interest_income (p : SpendingParams) (s : Portfolio) {delta : Int}
    (hd : 0 < delta) (hEq : p.cM = p.cB) (hCy : 0 < p.cY) (hR : 0 < p.r) :
    scaledSpend p (swap s delta) < scaledSpend p s := by
  rw [spending_falls_iff p s hd, hEq, Int.sub_self, Int.mul_zero]
  exact Int.mul_pos hCy hR


/-! ## Part 4: Concrete Witnesses (Non-Vacuity & Exact Cancellation) -/

/-- Sample portfolio (`M = 10`, `B = 32` in arbitrary accounting units). -/
def samplePortfolio : Portfolio := ⟨10, 32⟩

/-- Exact cancellation witness: `scale = 100`, `cM = 9`, `cB = 5`, `cY = 80`,
`r = 5`. These numbers were chosen arithmetically so that the two effects
cancel (`100 * (9 - 5) = 400 = 80 * 5`); they are not empirical estimates and
provide no evidence that a real swap would be neutral. -/
def cancelParams : SpendingParams where
  scale := 100
  scale_pos := by decide
  c0 := 1
  Y0 := 25
  cY := 80
  r := 5
  cM := 9
  cB := 5

theorem cancellation_witness_cM_ne_cB_yet_unchanged :
    cancelParams.cM ≠ cancelParams.cB ∧
    (swap samplePortfolio 32).wealth = samplePortfolio.wealth ∧
    scaledSpend cancelParams (swap samplePortfolio 32) = scaledSpend cancelParams samplePortfolio := by
  refine ⟨by decide, swap_preserves_wealth samplePortfolio 32, ?_⟩
  rw [spending_unchanged_iff cancelParams samplePortfolio (by decide)]
  decide


/-! ## Axiom Audit -/

#print axioms swap_preserves_wealth
#print axioms swap_spending_change
#print axioms spending_rises_iff
#print axioms spending_unchanged_iff
#print axioms spending_falls_iff
#print axioms rule1_wealth_and_fixed_income
#print axioms rule2_money_effect_larger
#print axioms rule3_lost_interest_income
#print axioms cancellation_witness_cM_ne_cB_yet_unchanged

end BondMoneySwap
