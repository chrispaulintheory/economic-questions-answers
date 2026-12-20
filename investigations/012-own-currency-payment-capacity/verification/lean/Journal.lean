import Std
set_option autoImplicit false
namespace Journal
-- Changes in the ten matched claims in accounts.py. Bullion is fixed.
structure Changes where
  cash : Int
  reserve : Int
  dep : Int
  tax : Int
  invoice : Int
  advance : Int
  bankBond : Int
  saverBond : Int
  transit : Int
  supplierDep : Int

def nets (z : Changes) : Prop :=
  z.cash + z.tax + z.transit = z.invoice + z.advance + z.bankBond + z.saverBond ∧
  z.advance = z.cash + z.reserve ∧
  z.reserve + z.bankBond = z.dep + z.transit + z.supplierDep ∧
  z.dep + z.saverBond = z.tax ∧
  z.invoice + z.supplierDep = 0

-- Receipts from tax, advance, bank and nonbank sale, amounts sent and finally credited.
def entries (t a b h s f : Int) : Changes :=
  ⟨t+a+b+h-s, s-t-b-h, -t-h, -t, -f, a, b, h, s-f, f⟩

theorem allEntries (t a b h s f : Int) : nets (entries t a b h s f) := by
  simp only [nets,entries]
  omega

theorem consolidated (z : Changes) (ok : nets z) :
    z.tax + z.transit = z.invoice + z.bankBond + z.saverBond + z.reserve := by
  unfold nets at ok
  omega

theorem noCommonLimit :
    (∀ horizon : Nat, ∃ limit : Nat, horizon ≤ limit) ∧
    ¬(∃ limit : Nat, ∀ horizon : Nat, horizon ≤ limit) := by
  refine ⟨fun n => ⟨n, Nat.le_refl _⟩, ?_⟩
  rintro ⟨l,h⟩
  exact Nat.not_succ_le_self _ (h (l+1))

theorem rollover (t : Nat) :
    t ≤ t+1 ∧ (t+1)-t = 1 ∧ (t+1)-t-1 = 0 ∧ t < t+1 := by omega

#print axioms allEntries
#print axioms consolidated
#print axioms noCommonLimit
#print axioms rollover
end Journal
