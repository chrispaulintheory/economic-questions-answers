import Std

set_option autoImplicit false
namespace Bills

-- Week 0 is the first issue date. Amounts are whole monetary units.
-- 'pay' includes all legacy debt service and excludes these new bills.
-- A new bill sells at par, has no coupon and pays its face once, 13 weeks later.
abbrev Flow := Nat → Nat
def noneSold : Flow := fun _ => 0

def total (f : Flow) : Nat → Nat
  | 0 => 0
  | t+1 => total f t + f t

def dueAfter (s : Flow) (k t : Nat) := if k ≤ t then s (t-k) else 0
def mature (s : Flow) := dueAfter s 13

-- At the opening of t, look back at the preceding k issues, or to inception.
def window (s : Flow) : Nat → Nat → Nat
  | 0, _ => 0
  | _+1, 0 => 0
  | k+1, t+1 => window s k t + s t
def stock (s : Flow) := window s 13

theorem redemption (s : Flow) (t : Nat) : mature s (t+13) = s t := by
  simp [mature, dueAfter]

theorem extendWindow (s : Flow) (k t : Nat) :
    window s (k+1) (t+1) = window s k (t+1) + dueAfter s k t := by
  induction k generalizing t with
  | zero => cases t <;> simp [window, dueAfter]
  | succ k ih =>
    cases t with
    | zero => cases k <;> simp [window, dueAfter]
    | succ t =>
      change window s (k+1) (t+1) + s (t+1) =
        window s k (t+1) + s (t+1) + dueAfter s (k+1) (t+1)
      have h : dueAfter s (k+1) (t+1) = dueAfter s k t := by simp [dueAfter]
      rw [ih t, h]
      omega

theorem turnover (s : Flow) (t : Nat) :
    stock s (t+1) + mature s t = stock s t + s t := by
  have h := extendWindow s 13 t
  exact h.symm

theorem windowMono {s cap : Flow} (h : ∀ t, s t ≤ cap t) (k t : Nat) :
    window s k t ≤ window cap k t := by
  induction k generalizing t with
  | zero => simp [window]
  | succ k ih =>
    cases t with
    | zero => simp [window]
    | succ t => exact Nat.add_le_add (ih t) (h t)

theorem windowBound (b k t : Nat) :
    window (fun _ => b) k t ≤ k*b := by
  induction k generalizing t with
  | zero => simp [window]
  | succ k ih =>
    cases t with
    | zero => simp [window]
    | succ t =>
      rw [window, Nat.succ_mul]
      exact Nat.add_le_add_right (ih t) b

-- Receipts, par issue proceeds and authorized new public credit settle first.
-- The equality with a natural closing balance rules out a hidden overdraft.
-- Settlement of covered instructions in full at the deadline is assumed.
def Pays (opening : Nat) (recv pay sale draw cash : Flow) : Prop :=
  cash 0 = opening ∧ ∀ t,
    cash (t+1) + pay t + mature sale t = cash t + recv t + sale t + draw t

theorem funded {o : Nat} {r p s a c : Flow} (h : Pays o r p s a c) (t : Nat) :
    p t + mature s t ≤ c t + r t + s t + a t := by
  have := h.2 t
  omega

-- Each new sale contributes to spendable cash, but repeated refinancing
-- cannot add up to more net bill funding than the outstanding stock.
theorem ledger {o : Nat} {r p s a c : Flow} (h : Pays o r p s a c) (n : Nat) :
    c n + total p n = o + total r n + stock s n + total a n := by
  induction n with
  | zero => simp [total, stock, window, h.1]
  | succ n ih =>
    have := h.2 n
    have := turnover s n
    simp only [total]
    omega

-- The converse constructs ONE cash path through all dates.
theorem cashTest (o : Nat) (r p s a : Flow) :
    (∃ c, Pays o r p s a c) ↔
    ∀ n, total p n ≤ o + total r n + stock s n + total a n := by
  constructor
  · rintro ⟨c,h⟩ n
    have := ledger h n
    omega
  · intro h
    refine ⟨fun n => o + total r n + stock s n + total a n - total p n, ?_, ?_⟩
    · simp [total, stock, window]
    · intro t
      have prev := h t
      have next := h (t+1)
      have := turnover s t
      simp only [total] at next ⊢
      omega

-- cap is an executable upper bound on par sales by week, independent of
-- earlier choices. The whole cap path must be jointly available.
def AuctionPlan (o : Nat) (r p cap : Flow) : Prop :=
  ∃ s c, (∀ t, s t ≤ cap t) ∧ Pays o r p s noneSold c

theorem zeroTotal (n : Nat) : total noneSold n = 0 := by
  induction n <;> simp_all [total, noneSold]

theorem auctionTest (o : Nat) (r p cap : Flow) :
    AuctionPlan o r p cap ↔ ∀ n, total p n ≤ o + total r n + stock cap n := by
  constructor
  · rintro ⟨s,c,limit,h⟩ n
    have book := ledger h n
    rw [zeroTotal] at book
    have bound : stock s n ≤ stock cap n := windowMono limit 13 n
    omega
  · intro h
    have test := (cashTest o r p cap noneSold).mpr (fun n => by
      rw [zeroTotal, Nat.add_zero]
      exact h n)
    obtain ⟨c, hc⟩ := test
    exact ⟨cap, c, fun _ => Nat.le_refl _, hc⟩

-- No sale, no Treasury advance. A positive balance is enough only while it lasts.
theorem noNewFunding (o : Nat) (r p : Flow) :
    (∃ c, Pays o r p noneSold noneSold c) ↔
    ∀ n, total p n ≤ o + total r n := by
  have z : ∀ k n, window noneSold k n = 0 := by
    intro k n
    have h := windowBound 0 k n
    change window (fun _ => 0) k n = 0
    simpa using h
  simp [cashTest, stock, z, zeroTotal]

-- Illustrative failure even with a positive auction every week at zero yield.
theorem boundedFailure (o b : Nat) : ¬ AuctionPlan o noneSold (fun _ => 1) (fun _ => b) := by
  intro plan
  have ones : ∀ n, total (fun _ => 1) n = n := by
    intro n
    induction n <;> simp_all [total]
  have bad := (auctionTest _ _ _ _).mp plan (o + 13*b + 1)
  rw [ones, zeroTotal, stock] at bad
  have := windowBound b 13 (o + 13*b + 1)
  omega

-- A causal strategy when any required par issue can be placed.
-- Every cohort is refinanced exactly on its own maturity date.
def roll (p : Flow) (t : Nat) : Nat :=
  p t + if 13 ≤ t then roll p (t-13) else 0
termination_by t

theorem rollRule (p : Flow) (t : Nat) :
    roll p t = p t + mature (roll p) t := by
  rw [roll]
  rfl

theorem billsOnly (p : Flow) :
    Pays 0 noneSold p (roll p) noneSold noneSold := by
  refine ⟨rfl, fun t => ?_⟩
  simp only [noneSold, Nat.zero_add, Nat.add_zero]
  exact (rollRule p t).symm

theorem debtOutstanding (p : Flow) (n : Nat) :
    stock (roll p) n = total p n := by
  have h := ledger (billsOnly p) n
  rw [zeroTotal] at h
  simp [noneSold] at h
  exact h.symm

theorem beforeFirstMaturity (s : Flow) (n : Nat) (early : n ≤ 13) :
    stock s n = total s n := by
  induction n with
  | zero => rfl
  | succ t ih =>
    have h := turnover s t
    have z : mature s t = 0 := if_neg (by omega : ¬ 13 ≤ t)
    rw [z, Nat.add_zero, ih (by omega)] at h
    exact h

#print axioms beforeFirstMaturity

-- A nonzero par sale pays today's invoice but no buyer comes at maturity.
def once : Flow := fun t => if t = 0 then 100 else 0
theorem failedRollover :
    (∀ n ≤ 13, total once n ≤ 0 + total noneSold n + stock once n) ∧
    ¬ AuctionPlan 0 noneSold once once := by
  constructor
  · intro n hn
    rw [beforeFirstMaturity once n hn]
    omega
  · intro plan
    exact (by decide : ¬ (total once 14 ≤ 0 + total noneSold 14 + stock once 14))
      ((auctionTest _ _ _ _).mp plan 14)

-- A different rule. The Fed can make a timely, uncapped zero-cost advance
-- to Treasury with no mandatory retirement date. Issuance is a choice.
def remaining (o : Nat) (r p s : Flow) : Flow
  | 0 => o
  | t+1 => (remaining o r p s t + r t + s t) - (p t + mature s t)
def needed (o : Nat) (r p s : Flow) (t : Nat) :=
  (p t + mature s t) - (remaining o r p s t + r t + s t)

theorem buyerIndependent (o : Nat) (r p s : Flow) :
    Pays o r p s (needed o r p s) (remaining o r p s) := by
  refine ⟨rfl, fun t => ?_⟩
  rw [remaining, needed]
  omega

theorem noSecurities (o : Nat) (r p : Flow) :
    ∃ a c, Pays o r p noneSold a c :=
  ⟨_, _, buyerIndependent o r p noneSold⟩

theorem minimumDraw (o : Nat) (r p s : Flow) (t x : Nat) :
    p t + mature s t ≤ remaining o r p s t + r t + s t + x ↔
    needed o r p s t ≤ x := by
  unfold needed
  omega

-- In the bills-only example a single bank can buy the whole issue BEFORE
-- Treasury spends. It borrows the purchase price from the Fed intraday.
-- The bank is also the deposit bank for every payee and holds all old bills.
-- Its reserve receipt (redemption plus transfers) retires the bank loan.
def Bridge (issue transfer redemption loan : Nat) : Prop :=
  issue ≤ loan ∧ transfer + redemption ≤ issue ∧
  loan - issue + transfer + redemption = loan

theorem bankBridge (p : Flow) (t : Nat) :
    Bridge (roll p t) (p t) (mature (roll p) t) (roll p t) ∧
    stock (roll p) (t+1) = stock (roll p) t + p t := by
  have price := rollRule p t
  have book := turnover (roll p) t
  unfold Bridge
  omega

-- The date of issue matters even with the identical rate and gross proceeds.
theorem firstDeadline :
    AuctionPlan 0 noneSold once (roll once) ∧
    ¬ AuctionPlan 0 noneSold once (fun t => if t = 0 then 0 else roll once (t-1)) := by
  refine ⟨⟨_, _, fun _ => Nat.le_refl _, billsOnly once⟩, ?_⟩
  intro plan
  have h := (auctionTest _ _ _ _).mp plan 1
  simp [total, once, noneSold, stock, window] at h

-- Identical riskless overnight contracts, no fees. The lender can hold
-- reserves and the borrower can use a standing Fed line, each at zero.
-- No actual trade is required. On positive principal par means 0% interest.
def overnight (principal repayment : Nat) : Prop :=
  principal ≤ repayment ∧ repayment ≤ principal

theorem overnightPrice (principal repayment : Nat) :
    overnight principal repayment ↔ repayment = principal := by
  unfold overnight
  omega

-- Joint witness. The same strategy works for every dated expenditure stream.
-- An outside option is available each day, a bill can be placed every week.
-- Neither the Fed nor Treasury forces a private trade by quoting a price.
theorem permanent (p : Flow) :
    ∃ quote : Nat → Nat → Nat, ∃ s : Flow,
      (∀ day principal, overnight principal (quote day principal) ∧
        quote day principal = principal) ∧
      Pays 0 noneSold p s noneSold noneSold ∧
      ∀ t, mature s (t+13) = s t ∧ Bridge (s t) (p t) (mature s t) (s t) := by
  exact ⟨fun _ principal => principal, roll p,
    fun _ principal => ⟨(overnightPrice _ _).mpr rfl, rfl⟩, billsOnly p,
    fun t => ⟨redemption _ t, (bankBridge p t).1⟩⟩

#print axioms overnightPrice
#print axioms permanent

-- One bill held to redemption. Quotes are cash amounts, including total
-- funding cost over 13 weeks. No-arbitrage and a willing buyer are distinct.
def willing (face price funding cost benefit : Nat) :=
  price + funding + cost ≤ face + benefit

theorem competitivePar (face price : Nat)
    (noProfit : face ≤ price + 0) (accepts : willing face price 0 0 0) :
    price = face := by
  unfold willing at accepts
  omega

theorem parChoice (face cost benefit : Nat) :
    willing face face 0 cost benefit ↔ cost ≤ benefit := by
  unfold willing
  omega

theorem zeroFunding :
    ¬ willing 100 100 0 1 0 ∧ willing 100 99 0 1 0 ∧ willing 100 100 0 1 1 := by
  simp [willing]

-- Signed changes for one bank, a recipient sector, Treasury and the Fed.
-- r and p here are taxes and transfers. a is permanent Treasury credit,
-- l net central bank lending to the bank (gross advance minus repayment).
theorem postings (r p s m a l : Int) :
    let cash := r+s+a-p-m
    let reserves := l+p+m-r-s
    let bills := s-m
    let deposits := p-r
    cash = bills + a + (r-p) ∧
    a+l = cash + reserves ∧
    reserves + bills = deposits + l ∧
    deposits = p-r ∧
    reserves + bills - l = p-r := by
  dsimp
  omega

#print axioms bankBridge
#print axioms firstDeadline
#print axioms competitivePar
#print axioms parChoice
#print axioms zeroFunding
#print axioms postings

#print axioms redemption
#print axioms extendWindow
#print axioms turnover
#print axioms windowMono
#print axioms windowBound
#print axioms funded
#print axioms ledger
#print axioms cashTest
#print axioms zeroTotal
#print axioms auctionTest
#print axioms noNewFunding
#print axioms boundedFailure
#print axioms rollRule
#print axioms billsOnly
#print axioms debtOutstanding
#print axioms failedRollover
#print axioms buyerIndependent
#print axioms noSecurities
#print axioms minimumDraw
end Bills
