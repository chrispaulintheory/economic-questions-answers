import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

set_option autoImplicit false

/-!
# Stabilization Under Policy Delay (Toy Control Model)

A minimal discrete-time model of a demand-minus-capacity gap `x t` subject to a
linear corrective rule (such as a fiscal tax rule or an interest-rate rule).

## What this file proves

1. **No delay (`Int`):** Under `x (t + 1) = x t - x t`, any starting gap closes
   to `0` in one period (`x t = 0` for all `t ≥ 1`).
2. **One-period delay, full strength (`Int`, `a = 1`):** Under
   `x (t + 2) = x (t + 1) - x t`, every trajectory is 6-periodic
   (`x (t + 6) = x t`), and any nonzero starting state (`x 0 ≠ 0 ∨ x 1 ≠ 0`)
   never settles at `0`.
3. **One-period delay, general gain `a : ℝ`:** Under
   `x (t + 2) = x (t + 1) - a * x t`, every trajectory converges to `0`
   **if and only if** `0 < a ∧ a < 1`.
   - Note: for `0 < a ≤ 1/4`, convergence is not necessarily monotonic from
     every initial state (e.g., at `a = 3/16` with `(x 0, x 1) = (1, 0)`,
     `x 2 = -3/16 < 0`, so the trajectory dips below zero before returning to `0`).
4. **No delay, general gain `a : ℝ`:** Under
   `x (t + 1) = x t - a * x t`, every trajectory converges to `0`
   **if and only if** `0 < a ∧ a < 2`.

## Scope & caveats

This is a **toy linear control model**. It illustrates standard discrete-time
stability under lag and applies symmetrically to this rule with exactly one
period of delay (fiscal or monetary). It does **not** measure actual fiscal or
monetary delays, multiplier magnitudes, nonlinearities, expectations, or
political lags in any real economy.

No `sorry`, no `admit`, and no custom axioms.
-/

namespace PolicyDelay

/-! ## Part 1: Integer Demand Gap — No Delay vs. One-Period Delay -/

/-- With no delay (`x (t + 1) = x t - x t`), a full-strength rule closes any
demand gap in one period. -/
theorem no_delay_closes_in_one_step (x : ℕ → ℤ)
    (h : ∀ t, x (t + 1) = x t - x t) :
    ∀ t, 1 ≤ t → x t = 0 := by
  intro t ht
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' ht
  have hk := h k
  omega

/-- With a one-period delay and strength `1` (`x (t + 2) = x (t + 1) - x t`),
every trajectory repeats with period 6: `x (t + 6) = x t`. -/
theorem one_period_delay_period_six (x : ℕ → ℤ)
    (h : ∀ t, x (t + 2) = x (t + 1) - x t) (t : ℕ) :
    x (t + 6) = x t := by
  have h0 : x (t + 2) = x (t + 1) - x t := h t
  have h1 : x (t + 3) = x (t + 2) - x (t + 1) := h (t + 1)
  have h2 : x (t + 4) = x (t + 3) - x (t + 2) := h (t + 2)
  have h3 : x (t + 5) = x (t + 4) - x (t + 3) := h (t + 3)
  have h4 : x (t + 6) = x (t + 5) - x (t + 4) := h (t + 4)
  omega

/-- Iterated 6-periodicity: `x (t + 6 * k) = x t` for all `k`. -/
theorem one_period_delay_period_six_mul (x : ℕ → ℤ)
    (h : ∀ t, x (t + 2) = x (t + 1) - x t) (t k : ℕ) :
    x (t + 6 * k) = x t := by
  induction k with
  | zero => simp
  | succ k ih =>
      have hstep : t + 6 * (k + 1) = (t + 6 * k) + 6 := by omega
      rw [hstep, one_period_delay_period_six x h, ih]

/-- Under `x (t + 2) = x (t + 1) - x t`, any nonzero starting state
(`x 0 ≠ 0 ∨ x 1 ≠ 0`) never settles at zero. -/
theorem one_period_delay_never_settles (x : ℕ → ℤ)
    (h : ∀ t, x (t + 2) = x (t + 1) - x t)
    (hne : x 0 ≠ 0 ∨ x 1 ≠ 0) :
    ¬ ∃ N : ℕ, ∀ t, N ≤ t → x t = 0 := by
  rintro ⟨N, hN⟩
  rcases hne with h0 | h1
  · have h6 : x (0 + 6 * N) = x 0 := one_period_delay_period_six_mul x h 0 N
    have hzero : x (0 + 6 * N) = 0 := hN (0 + 6 * N) (by omega)
    omega
  · have h6 : x (1 + 6 * N) = x 1 := one_period_delay_period_six_mul x h 1 N
    have hzero : x (1 + 6 * N) = 0 := hN (1 + 6 * N) (by omega)
    omega


/-! ## Part 2: Real Demand Gap — No Delay (`0 < a < 2`) vs. One-Period Delay (`0 < a < 1`) -/

/-- No-delay linear rule over `ℝ` with gain `a`. -/
def NoDelayRecurrence (a : ℝ) (x : ℕ → ℝ) : Prop :=
  ∀ t, x (t + 1) = x t - a * x t

private lemma noDelay_closed_form {a : ℝ} {x : ℕ → ℝ}
    (hx : NoDelayRecurrence a x) (t : ℕ) :
    x t = (1 - a) ^ t * x 0 := by
  induction t with
  | zero => simp
  | succ t ih =>
      rw [hx t, ih, pow_succ']
      ring

/-- No-delay benchmark over `ℝ`: every solution of `x (t + 1) = x t - a * x t`
converges to `0` if and only if `0 < a ∧ a < 2`. -/
theorem no_delay_tendsto_zero_iff (a : ℝ) :
    (∀ x : ℕ → ℝ, NoDelayRecurrence a x → Filter.Tendsto x Filter.atTop (nhds 0)) ↔
      (0 < a ∧ a < 2) := by
  constructor
  · intro hall
    have hrec : NoDelayRecurrence a (fun t : ℕ => (1 - a) ^ t) := by
      intro t
      dsimp only
      ring
    have htend : Filter.Tendsto (fun t : ℕ => (1 - a) ^ t) Filter.atTop (nhds 0) :=
      hall (fun t => (1 - a) ^ t) hrec
    have habs_lt : |1 - a| < 1 := by
      by_contra hge
      have hge : 1 ≤ |1 - a| := le_of_not_gt hge
      rw [Metric.tendsto_atTop] at htend
      obtain ⟨N, hN⟩ := htend (1 / 2) (by norm_num)
      have hdist := hN N (le_refl N)
      rw [Real.dist_eq, sub_zero, abs_pow] at hdist
      have hpow_ge : (1 : ℝ) ≤ |1 - a| ^ N := one_le_pow₀ hge
      linarith
    rw [abs_lt] at habs_lt
    constructor <;> linarith
  · rintro ⟨ha0, ha2⟩ x hx
    have habs_lt : |1 - a| < 1 := by
      rw [abs_lt]
      constructor <;> linarith
    have habs_pow : Filter.Tendsto (fun t : ℕ => |1 - a| ^ t) Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (abs_nonneg (1 - a)) habs_lt
    have hpow : Filter.Tendsto (fun t : ℕ => (1 - a) ^ t) Filter.atTop (nhds 0) := by
      rw [Metric.tendsto_atTop] at habs_pow ⊢
      intro ε hε
      obtain ⟨N, hN⟩ := habs_pow ε hε
      refine ⟨N, fun t ht => ?_⟩
      have hdist := hN t ht
      rw [Real.dist_eq, sub_zero, abs_of_nonneg (pow_nonneg (abs_nonneg _) t)] at hdist
      rw [Real.dist_eq, sub_zero, abs_pow]
      exact hdist
    have hmul : Filter.Tendsto (fun t : ℕ => (1 - a) ^ t * x 0) Filter.atTop (nhds 0) := by
      simpa using hpow.mul_const (x 0)
    exact hmul.congr (fun t => (noDelay_closed_form hx t).symm)

/-- One-period delayed linear rule over `ℝ` with gain `a`. -/
def Recurrence (a : ℝ) (x : ℕ → ℝ) : Prop :=
  ∀ t, x (t + 2) = x (t + 1) - a * x t

/-- Quadratic Lyapunov energy for `0 < a < 1`:
`V a u v = a * (1 + a) * u^2 - 2 * a * u * v + (1 + a) * v^2`. -/
private def V (a u v : ℝ) : ℝ :=
  a * (1 + a) * u ^ 2 - 2 * a * u * v + (1 + a) * v ^ 2

private lemma V_eq_sum_squares (a u v : ℝ) :
    V a u v = a * (u - v) ^ 2 + a ^ 2 * u ^ 2 + v ^ 2 := by
  unfold V
  ring

private lemma V_step_diff (a u v : ℝ) :
    V a u v - V a v (v - a * u) = a * (1 - a ^ 2) * u ^ 2 + a * (1 - a) * v ^ 2 := by
  unfold V
  ring

private lemma V_nonneg {a : ℝ} (ha : 0 < a) (u v : ℝ) : 0 ≤ V a u v := by
  rw [V_eq_sum_squares]
  nlinarith [sq_nonneg (u - v), sq_nonneg u, sq_nonneg v]

private lemma a_sq_mul_sq_le_V {a : ℝ} (ha : 0 < a) (u v : ℝ) :
    a ^ 2 * u ^ 2 ≤ V a u v := by
  rw [V_eq_sum_squares]
  nlinarith [sq_nonneg (u - v), sq_nonneg v]

private lemma V_le_three_sum_sq {a : ℝ} (ha0 : 0 < a) (ha1 : a < 1) (u v : ℝ) :
    V a u v ≤ 3 * (u ^ 2 + v ^ 2) := by
  rw [V_eq_sum_squares]
  have h1 : (u - v) ^ 2 ≤ 2 * (u ^ 2 + v ^ 2) := by nlinarith [sq_nonneg (u + v)]
  have h2 : a * (u - v) ^ 2 ≤ 2 * (u ^ 2 + v ^ 2) := by
    have : a * (u - v) ^ 2 ≤ 1 * (u - v) ^ 2 := by nlinarith [sq_nonneg (u - v)]
    linarith
  have ha2 : a ^ 2 ≤ 1 := by nlinarith
  have h3 : a ^ 2 * u ^ 2 ≤ u ^ 2 := by nlinarith [sq_nonneg u]
  nlinarith [sq_nonneg u, sq_nonneg v]

private lemma V_contraction {a : ℝ} (ha0 : 0 < a) (ha1 : a < 1) (u v : ℝ) :
    V a v (v - a * u) ≤ (1 - a * (1 - a) / 3) * V a u v := by
  have hdiff := V_step_diff a u v
  have hVle := V_le_three_sum_sq ha0 ha1 u v
  have hpos : 0 < a * (1 - a) := mul_pos ha0 (by linarith)
  have h1 : a * (1 - a) * (u ^ 2 + v ^ 2) ≤ a * (1 - a ^ 2) * u ^ 2 + a * (1 - a) * v ^ 2 := by
    have : a * (1 - a) ≤ a * (1 - a ^ 2) := by nlinarith
    nlinarith [sq_nonneg u]
  have h2 : a * (1 - a) / 3 * V a u v ≤ a * (1 - a) * (u ^ 2 + v ^ 2) := by
    nlinarith
  linarith

private lemma V_iter_bound {a : ℝ} (ha0 : 0 < a) (ha1 : a < 1)
    (x : ℕ → ℝ) (hx : Recurrence a x) (t : ℕ) :
    V a (x t) (x (t + 1)) ≤ (1 - a * (1 - a) / 3) ^ t * V a (x 0) (x 1) := by
  induction t with
  | zero => simp
  | succ t ih =>
      have hrho_nonneg : 0 ≤ 1 - a * (1 - a) / 3 := by
        have : a * (1 - a) ≤ 1 := by nlinarith [sq_nonneg (a - 1 / 2)]
        linarith
      have hstep : V a (x (t + 1)) (x (t + 2)) ≤
          (1 - a * (1 - a) / 3) * V a (x t) (x (t + 1)) := by
        rw [hx t]
        exact V_contraction ha0 ha1 (x t) (x (t + 1))
      calc
        V a (x (t + 1)) (x (t + 2))
            ≤ (1 - a * (1 - a) / 3) * V a (x t) (x (t + 1)) := hstep
        _ ≤ (1 - a * (1 - a) / 3) * ((1 - a * (1 - a) / 3) ^ t * V a (x 0) (x 1)) := by
              exact mul_le_mul_of_nonneg_left ih hrho_nonneg
        _ = (1 - a * (1 - a) / 3) ^ (t + 1) * V a (x 0) (x 1) := by
              rw [pow_succ']
              ring

/-- Sufficiency: when `0 < a < 1`, every solution to `x (t + 2) = x (t + 1) - a * x t`
converges to `0`. -/
theorem tendsto_zero_of_mem_Ioo {a : ℝ} (ha0 : 0 < a) (ha1 : a < 1)
    (x : ℕ → ℝ) (hx : Recurrence a x) :
    Filter.Tendsto x Filter.atTop (nhds 0) := by
  set ρ : ℝ := 1 - a * (1 - a) / 3
  have hρ0 : 0 ≤ ρ := by
    have : a * (1 - a) ≤ 1 := by nlinarith [sq_nonneg (a - 1 / 2)]
    dsimp [ρ]
    linarith
  have hρ1 : ρ < 1 := by
    have : 0 < a * (1 - a) := mul_pos ha0 (by linarith)
    dsimp [ρ]
    linarith
  have hpow : Filter.Tendsto (fun t : ℕ => ρ ^ t) Filter.atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hρ0 hρ1
  have hbound_tendsto :
      Filter.Tendsto (fun t : ℕ => ρ ^ t * V a (x 0) (x 1) / a ^ 2) Filter.atTop (nhds 0) := by
    have h1 := hpow.mul_const (V a (x 0) (x 1))
    have h2 := h1.div_const (a ^ 2)
    simpa using h2
  have hsq_tendsto : Filter.Tendsto (fun t : ℕ => (x t) ^ 2) Filter.atTop (nhds 0) := by
    refine squeeze_zero (fun t => sq_nonneg (x t)) (fun t => ?_) hbound_tendsto
    have ha2_pos : 0 < a ^ 2 := sq_pos_of_pos ha0
    have hle1 : a ^ 2 * (x t) ^ 2 ≤ V a (x t) (x (t + 1)) :=
      a_sq_mul_sq_le_V ha0 (x t) (x (t + 1))
    have hle2 : V a (x t) (x (t + 1)) ≤ ρ ^ t * V a (x 0) (x 1) :=
      V_iter_bound ha0 ha1 x hx t
    rw [le_div_iff₀ ha2_pos]
    linarith
  rw [Metric.tendsto_atTop] at hsq_tendsto ⊢
  intro ε hε
  obtain ⟨N, hN⟩ := hsq_tendsto (ε ^ 2) (sq_pos_of_pos hε)
  refine ⟨N, fun t ht => ?_⟩
  have hdist := hN t ht
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (sq_nonneg (x t))] at hdist
  rw [Real.dist_eq, sub_zero]
  have habs_sq : |x t| ^ 2 < ε ^ 2 := by simpa [sq_abs] using hdist
  nlinarith [abs_nonneg (x t)]

/-- Fundamental solution `u` with `(u 0, u 1) = (1, 0)`. -/
private def fundU (a : ℝ) : ℕ → ℝ
  | 0 => 1
  | 1 => 0
  | t + 2 => fundU a (t + 1) - a * fundU a t

/-- Fundamental solution `v` with `(v 0, v 1) = (0, 1)`. -/
private def fundV (a : ℝ) : ℕ → ℝ
  | 0 => 0
  | 1 => 1
  | t + 2 => fundV a (t + 1) - a * fundV a t

private lemma fundU_recurrence (a : ℝ) : Recurrence a (fundU a) :=
  fun _ => rfl

private lemma fundV_recurrence (a : ℝ) : Recurrence a (fundV a) :=
  fun _ => rfl

/-- Casoratian determinant identity:
`fundU a t * fundV a (t + 1) - fundU a (t + 1) * fundV a t = a ^ t`. -/
private lemma casoratian_eq_pow (a : ℝ) (t : ℕ) :
    fundU a t * fundV a (t + 1) - fundU a (t + 1) * fundV a t = a ^ t := by
  induction t with
  | zero =>
      simp [fundU, fundV]
  | succ t ih =>
      have hU : fundU a (t + 2) = fundU a (t + 1) - a * fundU a t := rfl
      have hV : fundV a (t + 2) = fundV a (t + 1) - a * fundV a t := rfl
      rw [hU, hV]
      calc
        fundU a (t + 1) * (fundV a (t + 1) - a * fundV a t) -
            (fundU a (t + 1) - a * fundU a t) * fundV a (t + 1)
            = a * (fundU a t * fundV a (t + 1) - fundU a (t + 1) * fundV a t) := by ring
        _ = a * a ^ t := by rw [ih]
        _ = a ^ (t + 1) := by rw [pow_succ']

/-- Necessity: if every solution to `x (t + 2) = x (t + 1) - a * x t`
converges to `0`, then `0 < a ∧ a < 1`. -/
theorem mem_Ioo_of_forall_tendsto_zero {a : ℝ}
    (hall : ∀ x : ℕ → ℝ, Recurrence a x → Filter.Tendsto x Filter.atTop (nhds 0)) :
    0 < a ∧ a < 1 := by
  constructor
  · -- Rule out `a ≤ 0` using the real root `r = (1 + √(1 - 4a)) / 2 ≥ 1`.
    by_contra hle
    have hle : a ≤ 0 := le_of_not_gt hle
    set r : ℝ := (1 + Real.sqrt (1 - 4 * a)) / 2
    have hdisc : 0 ≤ 1 - 4 * a := by linarith
    have hsqrt_ge : 1 ≤ Real.sqrt (1 - 4 * a) := by
      have : (1 : ℝ) ≤ 1 - 4 * a := by linarith
      simpa using Real.sqrt_le_sqrt this
    have hr_ge : 1 ≤ r := by
      dsimp [r]
      linarith
    have hr_sq : r ^ 2 = r - a := by
      have hsq : Real.sqrt (1 - 4 * a) ^ 2 = 1 - 4 * a := Real.sq_sqrt hdisc
      dsimp [r]
      nlinarith
    have hrec : Recurrence a (fun t : ℕ => r ^ t) := by
      intro t
      calc
        r ^ (t + 2) = r ^ t * r ^ 2 := by ring
        _ = r ^ t * (r - a) := by rw [hr_sq]
        _ = r ^ (t + 1) - a * r ^ t := by ring
    have htend : Filter.Tendsto (fun t : ℕ => r ^ t) Filter.atTop (nhds 0) :=
      hall (fun t => r ^ t) hrec
    rw [Metric.tendsto_atTop] at htend
    obtain ⟨N, hN⟩ := htend (1 / 2) (by norm_num)
    have hdist := hN N (le_refl N)
    rw [Real.dist_eq, sub_zero] at hdist
    have hpow_ge : (1 : ℝ) ≤ r ^ N := one_le_pow₀ hr_ge
    have habs : |r ^ N| = r ^ N := abs_of_nonneg (by linarith)
    linarith
  · -- Rule out `1 ≤ a` using the Casoratian `W(t) = a ^ t ≥ 1`.
    by_contra hge
    have hge : 1 ≤ a := le_of_not_gt hge
    have hU : Filter.Tendsto (fundU a) Filter.atTop (nhds 0) :=
      hall (fundU a) (fundU_recurrence a)
    have hV : Filter.Tendsto (fundV a) Filter.atTop (nhds 0) :=
      hall (fundV a) (fundV_recurrence a)
    have hU1 : Filter.Tendsto (fun t => fundU a (t + 1)) Filter.atTop (nhds 0) :=
      hU.comp (Filter.tendsto_add_atTop_nat 1)
    have hV1 : Filter.Tendsto (fun t => fundV a (t + 1)) Filter.atTop (nhds 0) :=
      hV.comp (Filter.tendsto_add_atTop_nat 1)
    have hW : Filter.Tendsto (fun t : ℕ => a ^ t) Filter.atTop (nhds 0) := by
      have hcomb := (hU.mul hV1).sub (hU1.mul hV)
      have hzero : (0 : ℝ) * 0 - 0 * 0 = 0 := by norm_num
      rw [hzero] at hcomb
      exact hcomb.congr (casoratian_eq_pow a)
    rw [Metric.tendsto_atTop] at hW
    obtain ⟨N, hN⟩ := hW (1 / 2) (by norm_num)
    have hdist := hN N (le_refl N)
    rw [Real.dist_eq, sub_zero] at hdist
    have hpow_ge : (1 : ℝ) ≤ a ^ N := one_le_pow₀ hge
    have habs : |a ^ N| = a ^ N := abs_of_nonneg (by linarith)
    linarith

/-- Main theorem: under the one-period delayed linear rule
`x (t + 2) = x (t + 1) - a * x t`, every starting trajectory converges to `0`
if and only if `0 < a ∧ a < 1`. -/
theorem tendsto_zero_iff (a : ℝ) :
    (∀ x : ℕ → ℝ, Recurrence a x → Filter.Tendsto x Filter.atTop (nhds 0)) ↔
      (0 < a ∧ a < 1) :=
  ⟨mem_Ioo_of_forall_tendsto_zero, fun ⟨h0, h1⟩ => tendsto_zero_of_mem_Ioo h0 h1⟩


/-! ## Axiom Audit -/

#print axioms no_delay_closes_in_one_step
#print axioms one_period_delay_period_six
#print axioms one_period_delay_never_settles
#print axioms no_delay_tendsto_zero_iff
#print axioms tendsto_zero_of_mem_Ioo
#print axioms mem_Ioo_of_forall_tendsto_zero
#print axioms tendsto_zero_iff

end PolicyDelay
