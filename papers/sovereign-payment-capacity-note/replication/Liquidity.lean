import SovereignPaymentCapacity
set_option autoImplicit false

namespace Liquidity
open SovereignPaymentCapacity

-- k indexes the number of completed payment events. The first event has index 0.
def total (a : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total a n + a n

def need (b r : Nat → Nat) (c : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => max (need b r c n) (total b (n+1) - (c + total r (n+1)))

-- A plan d is a sequence of nonnegative advances. No recycling within the horizon.
def feasible (b r : Nat → Nat) (c cap n : Nat) :=
  ∃ d : Nat → Nat, total d n ≤ cap ∧
    ∀ k, k ≤ n → total b k ≤ c + total r k + total d k

def draw (b r : Nat → Nat) (c k : Nat) :=
  need b r c (k+1) - need b r c k

theorem draws (b r : Nat → Nat) (c k : Nat) :
    total (draw b r c) k = need b r c k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [total, ih, draw]
    have h : need b r c k ≤ need b r c (k+1) := by
      rw [need]
      exact Nat.le_max_left _ _
    omega

theorem prefixes (b r : Nat → Nat) (c cap n : Nat) :
    need b r c n ≤ cap ↔ ∀ k, k ≤ n → total b k ≤ c + total r k + cap := by
  induction n with
  | zero =>
    constructor
    · intro _ k hk
      have : k = 0 := by omega
      subst k
      simp [total]
    · intro _
      exact Nat.zero_le _
  | succ n ih =>
    rw [need]
    constructor
    · intro h k hk
      by_cases e : k = n+1
      · subst k
        omega
      · exact ih.mp (by omega) k (by omega)
    · intro h
      have p := ih.mpr (fun k hk => h k (by omega))
      have q := h (n+1) (by omega)
      omega

theorem total_mono (a : Nat → Nat) {k n : Nat} (h : k ≤ n) :
    total a k ≤ total a n := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => rw [total]; omega

theorem minimum (b r : Nat → Nat) (c cap n : Nat) :
    feasible b r c cap n ↔ need b r c n ≤ cap := by
  constructor
  · rintro ⟨d, hd, hp⟩
    apply (prefixes b r c cap n).mpr
    intro k hk
    have p := hp k hk
    have m := total_mono d hk
    omega
  · intro h
    refine ⟨draw b r c, ?_, ?_⟩
    · rwa [draws]
    · intro k _
      rw [draws]
      exact (prefixes b r c (need b r c k) k).mp (by omega) k (by omega)

def balance (b r : Nat → Nat) (c k : Nat) :=
  c + total r k + need b r c k - total b k

-- The minimal plan uses precisely the top-up in the original recursive program.
theorem bridge (b r : Nat → Nat) (c k : Nat) :
    draw b r c k = b k - (balance b r c k + r k) ∧
    balance b r c (k+1) = closing (balance b r c k) (b k) (r k) := by
  have p := (prefixes b r c (need b r c k) k).mp (by omega) k (by omega)
  unfold draw balance closing
  simp only [need, total]
  omega

-- 1 denotes the issue path and 0 the path without this issue.
theorem decisive (b1 r1 b0 r0 : Nat → Nat) (c cap n : Nat) :
    (feasible b1 r1 c cap n ∧ ¬ feasible b0 r0 c cap n) ↔
    (need b1 r1 c n ≤ cap ∧ cap < need b0 r0 c n) := by
  rw [minimum,minimum]
  omega

-- Signed maxima before sale, while the instrument is outstanding and after maturity.
def peak (a m z : Int) := max 0 (max a (max m z))

theorem window (a m z q i k : Int) (hk : 0 ≤ k) (hi : 0 ≤ i) :
    (peak a (m-q) (z+i) ≤ k ∧ k < peak a m z) ↔
    (a ≤ k ∧ k < m ∧ m ≤ k+q ∧ z+i ≤ k) := by
  unfold peak
  omega

-- Certification straight from flows, including empty blocks and maturity beyond n.
def placement (j q k : Nat) := if k = j then q else 0

theorem once (j q k : Nat) :
    total (placement j q) k = if j < k then q else 0 := by
  induction k with
  | zero => simp [total]
  | succ k ih =>
    rw [total,ih,placement]
    split <;> split <;> split <;> omega

theorem splitDates (b r : Nat → Nat) (c cap n j m q i : Nat) (order : j < m) :
    feasible (fun t => b t + placement m (q+i) t)
      (fun t => r t + placement j q t) c cap n ↔
      ∀ k, k ≤ n →
        (k ≤ j → total b k ≤ c + total r k + cap) ∧
        (j < k → k ≤ m → total b k ≤ c + total r k + cap + q) ∧
        (m < k → total b k + i ≤ c + total r k + cap) := by
  have plus (a d : Nat → Nat) (k : Nat) :
      total (fun t => a t + d t) k = total a k + total d k := by
    induction k with
    | zero => rfl
    | succ t ih =>
      simp only [total,ih]
      omega
  rw [minimum,prefixes]
  constructor
  · intro h k hk
    specialize h k hk
    rw [plus,plus,once,once] at h
    split at h <;> split at h <;> omega
  · intro h k hk
    specialize h k hk
    rw [plus,plus,once,once]
    split <;> split <;> omega

#print axioms draws
#print axioms prefixes
#print axioms total_mono
#print axioms minimum
#print axioms bridge
#print axioms decisive
#print axioms window
#print axioms once
#print axioms splitDates
end Liquidity
