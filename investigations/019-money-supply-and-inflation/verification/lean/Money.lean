import Std
set_option autoImplicit false
namespace Money

-- Positive factors represented by common units or cleared denominators.
-- M and V are measured BEFORE multiplying. P and Y use matching scales.
structure Obs where
  m : Nat
  v : Nat
  p : Nat
  y : Nat
  posM : 0 < m
  posV : 0 < v
  posP : 0 < p
  posY : 0 < y
  book : m*v = p*y

-- What is the exact condition for a price increase?
theorem up (a b : Obs) :
    a.p < b.p ↔ a.m*a.v*b.y < b.m*b.v*a.y := by
  rw [a.book, b.book, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_comm b.y a.y]
  exact (Nat.mul_lt_mul_right (Nat.mul_pos a.posY b.posY)).symm

-- What about a fall, or no change?
theorem down (a b : Obs) :
    b.p < a.p ↔ b.m*b.v*a.y < a.m*a.v*b.y := up b a

theorem flat (a b : Obs) :
    a.p = b.p ↔ a.m*a.v*b.y = b.m*b.v*a.y := by
  have h := up a b
  have k := up b a
  omega

-- When is price growth exactly proportional to money growth?
theorem ratio (a b : Obs) :
    a.p*b.m = b.p*a.m ↔ a.v*b.y = b.v*a.y := by
  have h : (a.p*b.m)*(a.y*b.y) = (a.v*b.y)*(a.m*b.m) := by
    calc
      _ = a.p*a.y*(b.m*b.y) := by ac_rfl
      _ = _ := by rw [← a.book]; ac_rfl
  have k : (b.p*a.m)*(a.y*b.y) = (b.v*a.y)*(a.m*b.m) := by
    calc
      _ = b.p*b.y*(a.m*a.y) := by ac_rfl
      _ = _ := by rw [← b.book]; ac_rfl
  constructor
  · intro e
    apply Nat.eq_of_mul_eq_mul_right (Nat.mul_pos a.posM b.posM)
    rw [← h, ← k, e]
  · intro e
    apply Nat.eq_of_mul_eq_mul_right (Nat.mul_pos a.posY b.posY)
    rw [h, k, e]

-- With velocity and output fixed, prices scale with money.
theorem proportional (a b : Obs) (v : a.v = b.v) (y : a.y = b.y) :
    a.p*b.m = b.p*a.m := (ratio a b).mpr (by rw [v,y])

def start : Obs := ⟨10,2,2,10,by decide,by decide,by decide,by decide,by decide⟩
def slack : Obs := ⟨12,2,2,12,by decide,by decide,by decide,by decide,by decide⟩
def tight : Obs := ⟨10,2,4,5,by decide,by decide,by decide,by decide,by decide⟩
def twice : Obs := ⟨20,2,4,10,by decide,by decide,by decide,by decide,by decide⟩

-- Is money growth sufficient or necessary? Witnesses within positive books.
theorem counter :
    (start.m < slack.m ∧ slack.p = start.p ∧ slack.v = start.v) ∧
    (start.m = tight.m ∧ start.p < tight.p ∧ start.v = tight.v) ∧
    (start.m < twice.m ∧ start.p < twice.p ∧ start.y = twice.y ∧ start.v = twice.v) := by
  decide

-- A permanent upward step with fixed turnover and output raises prices once.
def jump (t : Nat) := if t = 0 then start else twice
theorem level :
    (jump 0).p < (jump 1).p ∧ ∀ t, (jump (t+1)).p = (jump (t+2)).p := by
  exact ⟨by decide, fun _ => rfl⟩

-- Constant turnover and capacity. Repeating a doubling raises price each date.
def growth (t : Nat) : Obs :=
  ⟨2^t,1,2^t,1,Nat.pow_pos (by decide),by decide,Nat.pow_pos (by decide),by decide,rfl⟩
theorem continued (t : Nat) :
    (growth t).m < (growth (t+1)).m ∧ (growth t).p < (growth (t+1)).p := by
  have pos := (growth t).posM
  simp only [growth, Nat.pow_succ] at *
  omega

-- Can a fixed deposit support continuing inflation? No bounded-turnover
-- premise here. The identity allows increasingly fast recirculation.
def turn (t : Nat) : Obs :=
  ⟨1,2^t,2^t,1,by decide,Nat.pow_pos (by decide),Nat.pow_pos (by decide),
    by decide,by simp⟩
theorem fast (t : Nat) :
    (turn t).m = (turn 0).m ∧ (turn t).p < (turn (t+1)).p :=
  ⟨rfl,(continued t).2⟩

-- Same liquid services when the Fed takes x of the bank's b bills at par.
theorem swap (r b x : Nat) (hx : x ≤ b) :
    (r+x)+(b-x) = r+b := by omega

-- With common nonportfolio state, dated shocks (including settled fiscal
-- flows) and transition depending on reserves and bills only via their sum,
-- do swap and retention give the same price path? Time zero is pre-action.
abbrev Path := Nat → Nat
def run {S : Type} (step : Nat → S → Nat → S) (s : S) (r b : Path) : Nat → S
  | 0 => s
  | t+1 => step t (run step s r b t) (r t+b t)

theorem same {S : Type} (step : Nat → S → Nat → S) (price : S → Nat)
    (s : S) (r b x : Path) (ok : ∀ t, x t ≤ b t) (n : Nat) :
    price (run step s (fun t => r t + x t) (fun t => b t - x t) n) =
    price (run step s r b n) := by
  apply congrArg price
  induction n with
  | zero => rfl
  | succ t ih => rw [run, run, ih, swap _ _ _ (ok t)]

-- Does equal total suffice when settlement balances alone enable an order?
def quote (r : Nat) := if 10 ≤ r then 12 else 10
theorem divergence : 0+10 = 10+0 ∧ quote 0 < quote 10 := by decide

#print axioms up
#print axioms down
#print axioms flat
#print axioms ratio
#print axioms proportional
#print axioms counter
#print axioms level
#print axioms continued
#print axioms fast
#print axioms swap
#print axioms same
#print axioms divergence
end Money
