import Rubinstein.Lecture05.LawOfDemand
import Rubinstein.Lecture06.HicksianProperties
import Exams.MIT14121.RepresentativeConsumer
import Exams.MIT14121.DeadweightLoss
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Investigation002
open Rubinstein.Lecture01 Rubinstein.Lecture04 Rubinstein.Lecture06
-- Any two cost minimizers, using the project's actual dual problem, including ties.
theorem dualVector {K : ℕ} {r : WeakPreference ↥(nonnegOrthant K)}
    {p q : Fin K → ℝ} {z a b : ↥(nonnegOrthant K)}
    (ha : IsDualSolution r p z a) (hb : IsDualSolution r q z b) :
    ∑ i, (q i - p i) * (b.val i - a.val i) ≤ 0 := by
  have A := ha.2 b hb.1
  have B := hb.2 a ha.1
  have E : ∑ i, (q i - p i) * (b.val i - a.val i) =
      ((∑ i, q i * b.val i) - ∑ i, q i * a.val i) +
      ((∑ i, p i * a.val i) - ∑ i, p i * b.val i) := by
    rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [E]
  linarith

theorem dualOwn {K : ℕ} {r : WeakPreference ↥(nonnegOrthant K)}
    {p q : Fin K → ℝ} {z a b : ↥(nonnegOrthant K)}
    (ha : IsDualSolution r p z a) (hb : IsDualSolution r q z b)
    (k : Fin K) (up : p k < q k) (fixed : ∀ j, j ≠ k → q j = p j) :
    b.val k ≤ a.val k := by
  have H := dualVector ha hb
  rw [Finset.sum_eq_single k] at H
  · by_contra! h
    exact (not_lt_of_ge H) (mul_pos (sub_pos.mpr up) (sub_pos.mpr h))
  · intro j _ hj
    rw [fixed j hj, sub_self, zero_mul]
  · simp

-- Even arbitrary menus with price-independent other costs suffice.
def Cheapest {X : Type*} (S : Set X) (units cost : X → ℝ) (p : ℝ) (a : X) : Prop :=
  a ∈ S ∧ ∀ b ∈ S, p * units a + cost a ≤ p * units b + cost b

theorem strictIff {X : Type*} {S : Set X} {u c : X → ℝ} {p q : ℝ} {a b : X}
    (up : p < q) (ha : Cheapest S u c p a) (hb : Cheapest S u c q b) :
    u b ≤ u a ∧ (u b < u a ↔ ¬ (Cheapest S u c p b ∧ Cheapest S u c q a)) := by
  have A := ha.2 b hb.1
  have B := hb.2 a ha.1
  have weak : u b ≤ u a := by
    by_contra! h
    linarith [mul_pos (sub_pos.mpr up) (sub_pos.mpr h)]
  refine ⟨weak, ?_, ?_⟩
  · intro h old
    have C := old.1.2 a ha.1
    have D := old.2.2 b hb.1
    linarith [mul_pos (sub_pos.mpr up) (sub_pos.mpr h)]
  · intro h
    apply lt_of_le_of_ne weak
    intro eq
    apply h
    rw [eq] at A B
    constructor
    · refine ⟨hb.1, fun d hd => ?_⟩
      rw [eq]
      linarith [ha.2 d hd]
    · refine ⟨ha.1, fun d hd => ?_⟩
      have T := hb.2 d hd
      rw [eq] at T
      linarith

theorem flatDual (p : ℝ) (hp : 0 < p) :
    Cheapest {x : ℝ × ℝ | 1 ≤ x.1 ∧ 1 ≤ x.2} Prod.fst Prod.snd p (1,1) ∧
    ∀ b, Cheapest {x : ℝ × ℝ | 1 ≤ x.1 ∧ 1 ≤ x.2} Prod.fst Prod.snd p b →
      b = (1,1) := by
  constructor
  · refine ⟨⟨le_rfl, le_rfl⟩, fun b hb => ?_⟩
    exact add_le_add (mul_le_mul_of_nonneg_left hb.1 hp.le) hb.2
  · intro b h
    have H : p * b.1 + b.2 ≤ p * 1 + 1 := h.2 (1,1) ⟨le_rfl, le_rfl⟩
    have A : 1 ≤ b.1 := h.1.1
    have B : 1 ≤ b.2 := h.1.2
    have E : b.1 = 1 := by
      by_contra! hn
      linarith [mul_pos hp (sub_pos.mpr (lt_of_le_of_ne A (Ne.symm hn)))]
    rw [E] at H
    exact Prod.ext E (show b.2 = 1 by linarith)

-- Unique optimum over the entire real budget triangle, by upper contour exclusion.
def Best (U : ℝ → ℝ → ℝ) (p m a b : ℝ) : Prop :=
  (0 ≤ a ∧ 0 ≤ b ∧ p*a+b ≤ m) ∧
  ∀ x y : ℝ, 0 ≤ x → 0 ≤ y → p*x+y ≤ m → U a b ≤ U x y → x = a ∧ y = b

noncomputable def staple (x y : ℝ) := min (8*x + 2*y - 38) (x+y)
noncomputable def capped (x y : ℝ) := min (4*x) 8 + y

theorem giffen : Best staple 2 18 4 10 ∧ Best staple 3 18 5 3 ∧ (4:ℝ) < 5 := by
  refine ⟨?_, ?_, by norm_num⟩ <;> constructor
  all_goals try norm_num
  all_goals
    intro x y hx hy budget h
    norm_num [staple, le_min_iff] at h
    constructor <;> linarith

theorem flatCash : Best capped 2 18 2 14 ∧ Best capped 3 18 2 12 := by
  constructor <;> constructor
  all_goals try norm_num
  all_goals
    intro x y hx hy budget h
    norm_num [capped] at h
    constructor <;> linarith [min_le_left (4*x) (8:ℝ), min_le_right (4*x) (8:ℝ)]

theorem twoBuyers :
    ∃ U : ℝ → ℝ → ℝ, ∃ a b c d : ℝ, Best U 2 18 a b ∧ Best U 3 18 c d ∧
      a + a < c + c :=
  ⟨staple, 4, 10, 5, 3, giffen.1, giffen.2.1, by norm_num⟩

theorem market {I : Type*} (s : Finset I) (x : I → ℝ → ℝ)
    (h : ∀ i ∈ s, Antitone (x i)) : Antitone (fun p => ∑ i ∈ s, x i p) := by
  intro p q hp
  exact Finset.sum_le_sum fun i hi => h i hi hp

-- Scalar finite decomposition. The bridge comparison is explicit.
theorem split (a b c : ℝ) : b - a = (c - a) + (b - c) := by ring

theorem bridge {p q m n : ℝ} (x : ℝ → ℝ → ℝ)
    (sub : x q n ≤ x p m) (cash : m ≤ n) :
    ((∀ i j, m ≤ i → i ≤ j → j ≤ n → x q i ≤ x q j) → x q m ≤ x p m) ∧
    (x p m < x q m → m < n ∧ x q n < x q m) := by
  constructor
  · intro normal
    exact (normal m n le_rfl cash le_rfl).trans sub
  · intro rise
    have H := sub.trans_lt rise
    exact ⟨lt_of_le_of_ne cash (by intro e; subst n; exact (lt_irrefl _ H)), H⟩

-- Revealed preference at the old-basket compensation point (other costs r,s).
theorem oldBasket {p q m a b r s : ℝ}
    (up : p < q) (spent : p*a+r = m) (feas : q*b+s ≤ q*a+r)
    (revealed : m ≤ p*b+s) : b ≤ a := by
  by_contra! h
  linarith [mul_pos (sub_pos.mpr up) (sub_pos.mpr h)]

-- The two dates require just a pairwise order on the new demand schedule.
theorem clearing {S D E : ℝ → ℝ} {p q : ℝ}
    (s : Monotone S) (old : D p = S p) (new : E q = S q)
    (shift : D p < E p) (pair : q ≤ p → E p ≤ E q) : p < q := by
  by_contra! h
  linarith [s h, pair h]

theorem productBest {p m : ℝ} (hp : 0 < p) (hm : 0 < m) :
    Best (fun x y => x*y) p m (m/(2*p)) (m/2) := by
  have E : p*(m/(2*p)) = m/2 := by field_simp
  constructor
  · exact ⟨by positivity, by positivity, by linarith⟩
  intro x y hx hy B H
  have R : (m/2)*(m/2) ≤ p*(x*y) := by
    calc
      _ = p*((m/(2*p))*(m/2)) := by rw [← mul_assoc, E]
      _ ≤ _ := mul_le_mul_of_nonneg_left H hp.le
  have T := mul_le_mul_of_nonneg_left B (mul_nonneg hp.le hx)
  have X : p*x = m/2 := by
    by_contra h
    nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr h)]
  have Y : m/2 ≤ y := by
    rw [← mul_assoc, X] at R
    exact le_of_mul_le_mul_left R (by positivity)
  exact ⟨mul_left_cancel₀ hp.ne' (X.trans E.symm), by linarith⟩

theorem productFall {p q m : ℝ} (hp : 0 < p) (up : p < q) (hm : 0 < m) :
    m/(2*q) < m/(2*p) :=
  div_lt_div_of_pos_left hm (by positivity) (by linarith)

-- Derive the missing revealed-preference premise from unique optimality.
theorem compensatedBest {U : ℝ → ℝ → ℝ} {p q m a r b s : ℝ}
    (up : p < q) (h : Best U p m a r) (spent : p*a+r = m)
    (k : Best U q (q*a+r) b s) : b ≤ a := by
  apply oldBasket up spent k.1.2.2
  by_contra! cheap
  have H : U a r ≤ U b s := by
    by_contra! bad
    obtain ⟨e, f⟩ := k.2 a r h.1.1 h.1.2.1 le_rfl bad.le
    rw [e, f] at bad
    exact (lt_irrefl _ bad)
  obtain ⟨e, f⟩ := h.2 b s k.1.1 k.1.2.1 cheap.le H
  rw [e, f, spent] at cheap
  exact (lt_irrefl _ cheap)

theorem finiteLaw {U : ℝ → ℝ → ℝ} {p q m a r s t : ℝ} (x : ℝ → ℝ → ℝ)
    (up : p < q) (old : Best U p m a r) (base : x p m = a) (spent : p*a+r = m)
    (comp : Best U q (q*a+r) (x q (q*a+r)) s) (_actual : Best U q m (x q m) t) :
    ((∀ i j, m ≤ i → i ≤ j → j ≤ q*a+r → x q i ≤ x q j) → x q m ≤ a) ∧
    (a < x q m → m < q*a+r ∧ x q (q*a+r) < x q m) := by
  have S := compensatedBest up old spent comp
  have M : m ≤ q*a+r := by linarith [mul_le_mul_of_nonneg_right up.le old.1.1]
  have T := bridge (p := p) (m := m) (n := q*a+r) x (S.trans_eq base.symm) M
  rw [base] at T
  exact T

-- Rerun. Separate feasibility from choice.
theorem contraction {p q m x y : ℝ} (up : p ≤ q) (hx : 0 ≤ x)
    (new : q*x+y ≤ m) : p*x+y ≤ m :=
  by linarith [mul_le_mul_of_nonneg_right up hx]

theorem maxFall {p q m : ℝ} (hp : 0 < p) (up : p < q) (hm : 0 < m) :
    m/q < m/p := div_lt_div_of_pos_left hm hp up

-- Both costs refer to two observed purchases at the same nominal budget.
def PairWA (p q m a r b s : ℝ) : Prop :=
  p*a+r = m ∧ q*b+s = m ∧
  (a ≠ b ∨ r ≠ s → p*b+s ≤ m → m < q*a+r) ∧
  (a ≠ b ∨ r ≠ s → q*a+r ≤ m → m < p*b+s)

theorem revealedRise :
    PairWA 2 3 18 4 10 5 3 ∧ Best staple 2 18 4 10 ∧
    Best staple 3 18 5 3 ∧ (4:ℝ)<5 ∧ (18:ℝ)/3 < 18/2 :=
  ⟨by norm_num [PairWA], giffen.1, giffen.2.1, by norm_num, by norm_num⟩

theorem stapleIncreasing {x y a b : ℝ} (hx : x ≤ a) (hy : y ≤ b)
    (h : x < a ∨ y < b) : staple x y < staple a b := by
  unfold staple
  apply lt_min
  · rcases h with h|h <;> linarith [min_le_left (8*x+2*y-38) (x+y)]
  · rcases h with h|h <;> linarith [min_le_right (8*x+2*y-38) (x+y)]

-- At the crossing the two affine scores agree. No competing point reaches it.
theorem intervalOpt {p : ℝ} (lo : 2 ≤ p) (hi : p ≤ 3) :
    Best staple p 18 (20/(7-p)) (18-p*(20/(7-p))) := by
  let a := 20/(7-p)
  have d : 0 < 7-p := by linarith
  have A : (7-p)*a = 20 := mul_div_cancel₀ _ d.ne'
  have B : 0 < a := div_pos (by norm_num) d
  have C : a ≤ 5 := (div_le_iff₀ d).mpr (by linarith)
  change Best staple p 18 a (18-p*a)
  constructor
  · refine ⟨B.le, ?_, by linarith⟩
    linarith [mul_le_mul_of_nonneg_right hi B.le]
  intro x y _ _ h U
  have eq : 8*a+2*(18-p*a)-38 = a+(18-p*a) := by linarith
  unfold staple at U
  rw [eq, min_self, le_min_iff] at U
  have V : x = a := by
    rcases lt_trichotomy x a with hxa|hxa|hxa
    · have H := mul_pos (show 0 < 4-p by linarith) (sub_pos.mpr hxa)
      linarith [U.1]
    · exact hxa
    · have H := mul_pos (show 0 < p-1 by linarith) (sub_pos.mpr hxa)
      linarith [U.2]
  subst x
  exact ⟨rfl, by linarith [U.2]⟩

theorem intervalRise {p q : ℝ} (up : p < q) (hi : q ≤ 3) :
    20/(7-p) < 20/(7-q) :=
  div_lt_div_of_pos_left (by norm_num) (by linarith) (by linarith)

-- No uniqueness is required. Compare any two choices by net benefit.
theorem quasiLaw {p q a b : ℝ} (up : p < q) (v : ℝ → ℝ)
    (old : v b - p*b ≤ v a - p*a) (new : v a - q*a ≤ v b - q*b) : b ≤ a := by
  by_contra! h
  linarith [mul_pos (sub_pos.mpr up) (sub_pos.mpr h)]

-- Arbitrary real-valued quantities. The size of the income offset matters.
theorem exactOffset (a b c : ℝ) :
    (b ≤ a ↔ b-c ≤ a-c) ∧ (b < a ↔ b-c < a-c) := by
  constructor <;> constructor <;> intro h <;> linarith

-- No single-valuedness of ordinary choices, no continuity. A rival reaching the
-- old score cannot be strictly cheaper at the old prices. The new buyer can
-- reach that score at the rebuy budget.
theorem weakComp {U : ℝ → ℝ → ℝ} {p q a b r s : ℝ} (up : p < q)
    (cheap : ∀ x y, 0 ≤ x → 0 ≤ y → U a r ≤ U x y → p*a+r ≤ p*x+y)
    (bx : 0 ≤ b) (sy : 0 ≤ s) (hb : q*b+s ≤ q*a+r) (reach : U a r ≤ U b s) :
    b ≤ a := oldBasket up rfl hb (cheap b s bx sy reach)

-- A binding or discrete one-unit choice can survive a range of prices.
theorem ticket {p m v : ℝ} (afford : p ≤ m) (worth : p < v) :
    0 ≤ m-p ∧ m < v + (m-p) := by constructor <;> linarith

#print axioms contraction
#print axioms maxFall
#print axioms revealedRise
#print axioms stapleIncreasing
#print axioms intervalOpt
#print axioms intervalRise
#print axioms quasiLaw
#print axioms exactOffset
#print axioms weakComp
#print axioms ticket
#print axioms compensatedBest
#print axioms finiteLaw
#print axioms clearing
#print axioms productBest
#print axioms productFall
#print axioms dualVector
#print axioms dualOwn
#print axioms strictIff
#print axioms flatDual
#print axioms giffen
#print axioms flatCash
#print axioms twoBuyers
#print axioms market
#print axioms split
#print axioms bridge
#print axioms oldBasket
#print axioms Rubinstein.Lecture05.compensated_law_of_demand
#print axioms Rubinstein.Lecture06.hicksianDemand_coord_le_of_price_increase
#print axioms Exams.MIT14121.PS4.exists_utilities_fixedShares_not_exists_positiveRepresentativeConsumer
#print axioms Exams.MIT14121.PS5.aux_dwl_antitoneOn_hicksian
end Investigation002
