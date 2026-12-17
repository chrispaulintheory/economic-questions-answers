import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Price
-- Any ordered price domain, including a tick grid or a bounded subtype.
section Order
variable {P Q : Type*} [LinearOrder P] [LinearOrder Q] {a b : P}

theorem exactTest (clears : P → Prop) (a : P) :
    (∀ p, clears p → a < p) ↔ ∀ p, p ≤ a → ¬clears p := by
  constructor
  · exact fun pRise p h c => (not_lt_of_ge h) (pRise p c)
  · exact fun exclude p c => lt_of_not_ge fun h => exclude p h c

theorem gap (E : P → ℝ) (down : Antitone E) (shock : 0 < E a)
    (clear : E b = 0) : a < b := by
  apply lt_of_not_ge
  intro h
  exact (not_lt_of_ge (down h)) (clear.symm ▸ shock : E b < E a)

theorem localShift (D₀ D₁ S₀ S₁ : P → Q) (old : D₀ a = S₀ a)
    (new : D₁ b = S₁ b) (shock : D₀ a < D₁ a) (fixed : S₁ a ≤ S₀ a)
    (down : Antitone D₁) (up : Monotone S₁) : a < b := by
  apply lt_of_not_ge
  intro h
  exact (not_le_of_gt shock) (calc
    D₁ a ≤ D₁ b := down h
    _ = S₁ b := new
    _ ≤ S₁ a := up h
    _ ≤ S₀ a := fixed
    _ = D₀ a := old.symm)

theorem atNew (D S : P → Q) (old : D a = S a) (short : D b < S b)
    (down : Antitone D) (up : Monotone S) : a < b := by
  apply lt_of_not_ge
  intro h
  exact (not_le_of_gt short) ((up h).trans (old.ge.trans (down h)))

theorem weakPrice (D S : P → Q) (new : D b = S b) (shock : S a ≤ D a)
    (down : Antitone D) (up : StrictMono S) : a ≤ b := by
  apply le_of_not_gt
  intro h
  exact (not_le_of_gt (up h)) (shock.trans ((down h.le).trans new.le))

theorem quantity (S : P → Q) (up : Monotone S) (rise : a < b) :
    S a ≤ S b := up rise.le

-- Relational clearing. Only cross-price ordering is required.
theorem relationPrice (D S : P → Q → Prop) {x y z : Q}
    (extra : D a x) (base : S a y) (strict : y < x)
    (down : ∀ p q u v, p < q → D p u → D q v → v ≤ u)
    (up : ∀ p q u v, p < q → S p u → S q v → u ≤ v)
    (newD : D b z) (newS : S b z) : a ≤ b := by
  apply le_of_not_gt
  intro h
  exact (not_le_of_gt strict) ((down b a z x h newD extra).trans (up b a z y h newS base))

omit [LinearOrder Q] in
theorem relationStrict (D S : P → Q → Prop) (weak : a ≤ b)
    (noOverlap : ∀ z, D a z → ¬ S a z) {z : Q} (d : D b z) (s : S b z) :
    a < b := by
  exact lt_of_le_of_ne weak (fun h => noOverlap z (h.symm ▸ d) (h.symm ▸ s))

theorem profitOrder (f g : P → ℝ) (old : ∀ p, f p ≤ f a)
    (new : ∀ p, g p ≤ g b) (idiff : StrictMono (fun p => g p - f p)) : a ≤ b := by
  apply le_of_not_gt
  intro h
  have hh : g b - f b < g a - f a := idiff h
  linarith [old b, new a]
theorem producer (cost : ℝ → ℝ) (p r x y : ℝ) (rise : p < r)
    (old : p*y - cost y ≤ p*x - cost x)
    (new : r*x - cost x ≤ r*y - cost y) : x ≤ y := by
  apply le_of_not_gt
  intro h
  linarith [mul_pos (sub_pos.mpr rise) (sub_pos.mpr h)]

theorem weakID (f g : P → ℝ) (old : ∀ p, f p ≤ f a)
    (greatest : ∀ p, g b ≤ g p → p ≤ b)
    (idiff : Monotone (fun p => g p - f p)) : a ≤ b := by
  apply le_of_not_gt
  intro h
  have hh : g b - f b ≤ g a - f a := idiff h.le
  exact (not_le_of_gt h) (greatest a (by linarith [old b]))
end Order

theorem conventional : (10 - (5:ℝ) = 5) ∧ (14 - (7:ℝ) = 7) ∧
    (∀ p : ℝ, 10-p < 14-p) ∧ (5:ℝ) < 7 := by
  refine ⟨by norm_num, by norm_num, ?_, by norm_num⟩
  intro p
  linarith

-- At unit cost 4 every quantity from 0 to 12 is optimal at price 4.
theorem horizontal : (∀ p : ℝ, 10-p < 14-p) ∧
    (10 - (4:ℝ) ∈ Set.Icc (0:ℝ) 12) ∧ (14 - (4:ℝ) ∈ Set.Icc (0:ℝ) 12) ∧
    (∀ q : ℝ, 4*q - 4*q = 0) := by
  refine ⟨fun p => by linarith, ?_, ?_, fun q => by ring⟩ <;> norm_num [Set.mem_Icc]

theorem descending : (∀ p : ℝ, 10-p < 12-p) ∧
    (∀ p : ℝ, 10-p = 16-2*p ↔ p = 6) ∧
    (∀ p : ℝ, 12-p = 16-2*p ↔ p = 4) ∧ (4:ℝ) < 6 := by
  refine ⟨fun p => by linarith, ?_, ?_, by norm_num⟩ <;>
    intro p <;> constructor <;> intro h <;> linarith

theorem risingDemand : (∀ p : ℝ, 2 ≤ p → 2*p-2 > 2*p-3) ∧
    (∀ p : ℝ, 2*p-3 = p ↔ p = 3) ∧
    (∀ p : ℝ, 2*p-2 = p ↔ p = 2) := by
  refine ⟨fun p h => by linarith, ?_, ?_⟩ <;>
    intro p <;> constructor <;> intro h <;> linarith

theorem profitIdentity (A B c p : ℝ) :
    4*B*((p-c)*(A-B*p)) = (A-B*c)^2 - (2*B*p-(A+B*c))^2 := by ring

def Best (D : ℝ → ℝ) (x : ℝ) : Prop :=
  x ∈ Set.Icc (2:ℝ) 9 ∧ ∀ p ∈ Set.Icc (2:ℝ) 9, p ≠ x → (p-2)*D p < (x-2)*D x

theorem linearBest (A B x : ℝ) (hB : 0 < B) (hx : x ∈ Set.Icc (2:ℝ) 9)
    (vertex : 2*B*x = A+2*B) : Best (fun p => A-B*p) x := by
  refine ⟨hx, fun p _hne h => ?_⟩
  have hsq := mul_pos hB (sq_pos_of_ne_zero (sub_ne_zero.mpr h))
  dsimp
  nlinarith [congrArg (fun z => z*(p-x)) vertex]

theorem allSigns :
    Best (fun p => 12-1*p) 7 ∧ Best (fun p => 14-1*p) 8 ∧
    Best (fun p => 24-2*p) 7 ∧ Best (fun p => 22-2*p) (13/2) ∧
    (∀ p ∈ Set.Icc (2:ℝ) 9, 0 < 12-p ∧ 12-p < 14-p ∧
       12-p < 24-2*p ∧ 12-p < 22-2*p) ∧ (13/2:ℝ) < 7 ∧ (7:ℝ) < 8 := by
  have demand : ∀ p ∈ Set.Icc (2:ℝ) 9, 0 < 12-p ∧ 12-p < 14-p ∧
       12-p < 24-2*p ∧ 12-p < 22-2*p := by
    intro p hp
    have hu := hp.2
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  refine ⟨linearBest 12 1 7 ?_ ?_ ?_, linearBest 14 1 8 ?_ ?_ ?_,
    linearBest 24 2 7 ?_ ?_ ?_, linearBest 22 2 (13/2) ?_ ?_ ?_, demand, ?_, ?_⟩ <;>
    norm_num [Set.mem_Icc]


theorem adjustment (p k : ℝ) :
    (p + k*(14-p-p))-7 = (1-2*k)*(p-7) := by ring

theorem movingSupply :
    (∀ p : ℝ, 10-p < 14-p) ∧ (10-(5:ℝ) = 5) ∧ (14-(4:ℝ) = 4+6) ∧ (4:ℝ)<5 := by
  refine ⟨fun p => by linarith, by norm_num, by norm_num, by norm_num⟩

theorem cycle : (∀ p : ℝ, 14-p=p ↔ p=7) ∧
    (5+(14-5-(5:ℝ))=9) ∧ (9+(14-9-(9:ℝ))=5) := by
  refine ⟨?_, by norm_num, by norm_num⟩
  intro p
  constructor <;> intro h <;> linarith
end Price

#print axioms Price.exactTest
#print axioms Price.gap
#print axioms Price.localShift
#print axioms Price.atNew
#print axioms Price.weakPrice
#print axioms Price.quantity
#print axioms Price.relationPrice
#print axioms Price.relationStrict
#print axioms Price.profitOrder
#print axioms Price.producer
#print axioms Price.weakID
#print axioms Price.conventional
#print axioms Price.horizontal
#print axioms Price.descending
#print axioms Price.risingDemand
#print axioms Price.profitIdentity
#print axioms Price.linearBest
#print axioms Price.allSigns
#print axioms Price.adjustment
#print axioms Price.movingSupply
#print axioms Price.cycle
