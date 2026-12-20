import Std
set_option autoImplicit false

namespace FedPurchases

-- One cutoff of the par model. Treasury has cash including receipts, owes
-- spend plus maturing face, and exchanges roll of that face held by the Fed.
-- Primary buyers can settle at most place. Of this issue they can retain
-- at most keep and resell at most take to the Fed. These are joint capacities.
-- Replacing the Fed's own principal is separate from raising new cash.
def CanSettle (cash spend face roll place keep take : Nat) : Prop :=
  roll ≤ face ∧ ∃ issued held bought : Nat,
    issued ≤ place ∧ held ≤ keep ∧ bought ≤ take ∧ issued = held + bought ∧
    spend + face ≤ cash + roll + issued

-- The secondary purchase never enters Treasury's cash a second time.
theorem cutoff (c p m r d h f : Nat) :
    CanSettle c p m r d h f ↔
    r ≤ m ∧ p + m ≤ c + r + d ∧ p + m ≤ c + r + h + f := by
  constructor
  · rintro ⟨hr, x, y, z, hx, hy, hz, sale, cover⟩
    omega
  · rintro ⟨hr, hd, hf⟩
    let x := (p + m) - (c + r)
    exact ⟨hr, x, min x h, x - h, by omega, by omega, by omega, by omega, by omega⟩

-- If the Fed exchanges every maturing bill and takes the full new amount
-- in the market, no one needs to retain the new bills outside the Fed.
theorem zeroRetention (c p m d f : Nat) :
    CanSettle c p m m d 0 f ↔ p ≤ c + d ∧ p ≤ c + f := by
  rw [cutoff]
  omega

-- With no primary placement, exchanging all maturities leaves just opening
-- funds available for other payments, however large the secondary offer.
theorem noPlacement (c p m h f : Nat) :
    CanSettle c p m m 0 h f ↔ p ≤ c := by
  rw [cutoff]
  omega

-- The same 100 redemption, first with no new spending, then 20 more.
theorem exampleCases :
    CanSettle 0 0 100 100 0 0 0 ∧
    ¬ CanSettle 0 20 100 100 0 0 1000 ∧
    CanSettle 0 20 100 100 20 0 20 ∧
    ¬ CanSettle 0 20 100 100 19 0 20 ∧
    ¬ CanSettle 0 20 100 100 20 0 19 := by
  simp [cutoff]

#print axioms cutoff
#print axioms zeroRetention
#print axioms noPlacement
#print axioms exampleCases
end FedPurchases
