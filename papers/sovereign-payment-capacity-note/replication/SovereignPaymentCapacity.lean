import Std
set_option autoImplicit false

namespace SovereignPaymentCapacity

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

#print axioms sequence

end SovereignPaymentCapacity
