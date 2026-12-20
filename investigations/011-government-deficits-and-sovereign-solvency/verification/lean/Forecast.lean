import Std
set_option autoImplicit false
namespace Horizon
-- Each line is a face amount times an incremental coupon, in bp.
def principal : List (Nat × Nat) → Nat
  | [] => 0
  | (f, _) :: rest => f + principal rest
def cost : List (Nat × Nat) → Nat
  | [] => 0
  | (f, r) :: rest => f*r + cost rest

theorem capped (book : List (Nat × Nat)) (k : Nat)
    (h : ∀ p ∈ book, p.2 ≤ k) : cost book ≤ principal book * k := by
  induction book with
  | nil => simp [cost, principal]
  | cons p ps ih =>
    rcases p with ⟨f, r⟩
    have h₁ : r ≤ k := h (f,r) (by simp)
    have h₂ := ih (fun a ha => h a (by simp [ha]))
    simp only [cost, principal, Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left f h₁) h₂

theorem below (book : List (Nat × Nat)) (k gap : Nat)
    (h : ∀ p ∈ book, p.2 ≤ k) (g : principal book * k < gap) :
    cost book < gap := Nat.lt_of_le_of_lt (capped book k h) g

theorem sharp : cost [(30,518),(20,518)] = principal [(30,518),(20,518)]*518 ∧
    cost [(30,518),(20,519)] > principal [(30,518),(20,519)]*518 := by decide

-- Stock feedback in fixed units and nonnegative integer coefficients
def loop (a u : Nat) : Nat → Nat
  | 0 => 0
  | t+1 => a * loop a u t + u

theorem grows (a u : Nat) (ha : 1 ≤ a) (hu : 0 < u) (t : Nat) :
    loop a u t < loop a u (t+1) := by
  have h := Nat.mul_le_mul_right (loop a u t) ha
  rw [Nat.one_mul] at h
  rw [loop]
  omega

theorem horizon : loop 2 1 5 < 40 ∧ 40 ≤ loop 2 1 6 ∧ loop 1 1 6 < 40 := by decide

def funds (c due cap : Nat) := ∃ q, q ≤ cap ∧ due ≤ c + q
theorem threshold (c due cap : Nat) : funds c due cap ↔ due ≤ c+cap := by
  constructor
  · rintro ⟨q,h,hq⟩
    omega
  · intro h
    exact ⟨due-c,by omega,by omega⟩

theorem switches : ¬ funds 20 100 72 ∧ funds 20 100 90 ∧
    ¬ funds 20 100 60 ∧ funds 20 100 (60+20) ∧
    ¬ funds 7 12 3 ∧ funds 7 10 3 := by simp [threshold]

-- All bills in sequence, even when every attempted market rollover fails.
def closing (cash bill market : Nat) :=
  cash + market + (bill - (cash+market)) - bill
def Executes (bill bid : Nat → Nat) : Nat → Nat → Nat → Prop
  | 0, _, _ => True
  | n+1, t, cash => bill t ≤ cash + bid t + (bill t - (cash + bid t)) ∧
      Executes bill bid n (t+1) (closing cash (bill t) (bid t))
theorem sequence (bill bid : Nat → Nat) (n t cash : Nat) :
    Executes bill bid n t cash := by
  induction n generalizing t cash with
  | zero => trivial
  | succ n ih =>
    rw [Executes]
    exact ⟨by omega,ih _ _⟩

-- GDP, debt, primary gap proportional to 2^t. Zero coupon.
def debt (t : Nat) := 2^t
def income (t : Nat) := 2 * debt t
theorem growing (t : Nat) :
    debt (t+1) = debt t + debt t ∧ 0 < debt t ∧
    debt t < debt (t+1) ∧ income (t+1) = 2 * debt (t+1) ∧
    closing 0 (debt t + debt t) 0 = 0 := by
  have h : 0 < debt t := Nat.pow_pos (by decide)
  have e : debt (t+1) = debt t * 2 := by simp [debt, Nat.pow_succ]
  unfold income closing
  omega

theorem unbounded (t : Nat) : t < debt t := by
  induction t with
  | zero => decide
  | succ t ih => exact Nat.lt_of_le_of_lt ih (growing t).2.2.1

-- An identical net public balance permits different private impairment.
def BankOK (assets claims : Nat) := claims ≤ assets
theorem balance (revenue spending : Nat) (h : revenue ≥ spending) :
    ∃ initial after claims : Nat, spending ≤ revenue ∧ BankOK initial claims ∧
      after < initial ∧ ¬ BankOK after claims := by
  exact ⟨100,80,90,h,by simp [BankOK],by decide,by simp [BankOK]⟩

-- Zero interest and no seigniorage. Finite identity retains terminal stock.
theorem terminal (b d n : Nat) (hb : 0 < b) :
    b + n*d > 0 ∧ b + (n+1)*d = b + n*d + d := by
  rw [Nat.succ_mul]
  omega

theorem realGap : funds 0 100 100 ∧ (100:Nat) / 2 < 100 / 1 := by simp [threshold]

#print axioms capped
#print axioms below
#print axioms sharp
#print axioms grows
#print axioms horizon
#print axioms threshold
#print axioms switches
#print axioms sequence
#print axioms growing
#print axioms unbounded
#print axioms balance
#print axioms terminal
#print axioms realGap
end Horizon
