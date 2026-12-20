import Std
set_option autoImplicit false
namespace Capacity

def Feasible (b p l : Nat) := ∃ m : Nat, m ≤ l ∧ p ≤ b + m

theorem cutoff (b p l : Nat) : Feasible b p l ↔ p ≤ b+l := by
  constructor
  · rintro ⟨m, hm, hp⟩
    omega
  · intro h
    exact ⟨p-b, by omega, by omega⟩

theorem leastFunds (b p m : Nat) : p ≤ b+m ↔ p-b ≤ m := by omega

theorem edges : Feasible 20 100 80 ∧ ¬Feasible 20 100 79 ∧
    Feasible 0 0 0 ∧ Feasible 101 100 0 ∧ ¬Feasible 0 1 0 := by
  simp [cutoff]

-- Account coordinates before a single deadline. The time spent advancing is
-- represented by available ticks after reserving time for final settlement.
structure Rules where
  permit : Bool
  lag : Nat
  slack : Nat

structure Book where
  cash : Nat
  reserves : Nat
  privateLoan : Nat
  advance : Nat
  deposit : Nat
  openClaim : Bool

def initial (b : Nat) : Book := ⟨b,0,0,0,0,true⟩
def access (r : Rules) := r.permit = true ∧ r.lag ≤ r.slack

-- One short decision window. A draw is authorized once while the claim is open.
-- The bank may obtain any quantity against a loan, independently of Treasury.
inductive Step (r : Rules) (p : Nat) : Book → Book → Prop where
  | issue (s : Book) (n : Nat) :
      Step r p s {s with reserves := s.reserves+n, privateLoan := s.privateLoan+n}
  | draw (s : Book) (n : Nat) (h : access r) (fresh : s.advance = 0)
      (pending : s.openClaim = true) :
      Step r p s {s with cash := s.cash+n, advance := n}
  | settle (s : Book) (pending : s.openClaim = true) (funds : p ≤ s.cash) :
      Step r p s {s with cash := s.cash-p, reserves := s.reserves+p, deposit := s.deposit+p, openClaim := false}

inductive Path (r : Rules) (p b : Nat) : Book → Prop where
  | start : Path r p b (initial b)
  | next {s t : Book} : Path r p b s → Step r p s t → Path r p b t

def Paid (s : Book) (p : Nat) := s.openClaim = false ∧ s.deposit = p
def canPay (r : Rules) (b p : Nat) := ∃ s, Path r p b s ∧ Paid s p
def Issuer (r : Rules) := ∀ (p n : Nat) (s : Book),
    ∃ t, Step r p s t ∧ t.reserves = s.reserves+n ∧ t.privateLoan = s.privateLoan+n

theorem issues (r : Rules) : Issuer r := by
  intro p n s
  exact ⟨_, .issue s n, rfl, rfl⟩

theorem route {r : Rules} (b p : Nat) (a : access r) : canPay r b p := by
  have first := Step.draw (p:=p) (initial b) (p-b) a rfl rfl
  exact ⟨_, .next (.next .start first) (.settle _ rfl (by simp [initial]; omega)), rfl, by simp [initial]⟩

theorem noAccess {r : Rules} {p b : Nat} (ha : ¬access r) (small : b < p)
    {s : Book} (hist : Path r p b s) : s.openClaim = true ∧ s.cash = b := by
  induction hist with
  | start => exact ⟨rfl,rfl⟩
  | next _ st ih =>
    cases st with
    | issue => exact ih
    | draw _ a _ _ => exact (ha a).elim
    | settle _ enough => omega

theorem institutional (r : Rules) (b p : Nat) :
    canPay r b p ↔ p ≤ b ∨ access r := by
  constructor
  · rintro ⟨s,h,d,_⟩
    by_cases a : access r
    · exact Or.inr a
    left
    exact Nat.le_of_not_lt fun lt => by
      have := (noAccess a lt h).1
      simp [d] at this
  · rintro (h | a)
    · exact ⟨_, .next .start (.settle _ rfl h), rfl, by simp [initial]⟩
    · exact route b p a

def closedRule : Rules := ⟨false,0,1⟩
def fast : Rules := ⟨true,1,1⟩
def slow : Rules := ⟨true,2,1⟩

theorem blocked : Issuer closedRule ∧ Path closedRule 100 20 (initial 20) ∧
    ¬canPay closedRule 20 100 := by
  exact ⟨issues _, .start, by simp [institutional,access,closedRule]⟩

theorem timing : Issuer slow ∧ ¬canPay slow 20 100 ∧ canPay fast 20 100 := by
  exact ⟨issues _, by simp [institutional,access,slow], route _ _ (by simp [access,fast])⟩

-- External financial assets, reserve liabilities and outstanding supplier claim.
def publicView (s : Book) (p : Nat) :=
  (s.privateLoan,s.reserves,if s.openClaim then p else 0)

theorem lostDecision : ∃ r q : Rules, ∃ s t : Book,
    Issuer r ∧ Issuer q ∧ Path r 100 20 s ∧ Path q 100 20 t ∧
    publicView s 100 = publicView t 100 ∧ canPay r 20 100 ∧ ¬canPay q 20 100 := by
  exact ⟨fast,closedRule,initial 20,initial 20,issues _,issues _,.start,.start,
    rfl,timing.2.2,blocked.2.2⟩

-- Conservation of T and CB net positions and bank and supplier positions.
-- Nat sums on opposite sides avoid truncated subtraction.
def Balanced (s : Book) (p b : Nat) :=
  s.cash + s.deposit = b + s.advance ∧
  s.privateLoan + s.advance + b = s.cash + s.reserves ∧
  s.reserves = s.privateLoan + s.deposit ∧
  s.deposit + (if s.openClaim then p else 0) = p

theorem books {r : Rules} {p b : Nat} {s : Book} (h : Path r p b s) :
    Balanced s p b := by
  induction h with
  | start => simp [Balanced,initial]
  | next _ st ih =>
    unfold Balanced at *
    cases st with
    | issue => simp only; omega
    | draw _ _ _ _ => simp only; omega
    | settle pending _ => simp [pending] at ih ⊢; omega

-- Any balanced posting, including tax collection and the two bond sales.
theorem posting (a l w da dl dw : Int) (old : a=l+w) (journal : da=dl+dw) :
    a+da = (l+dl)+(w+dw) := by omega

def plan (x y : Nat) := x ≤ 60 ∧ y ≤ 60 ∧ x+y ≤ 100
theorem competing :
    (∃ x y, plan x y ∧ x = 60) ∧ (∃ x y, plan x y ∧ y = 60) ∧
    ¬(∃ x y, plan x y ∧ x = 60 ∧ y = 60) := by
  refine ⟨⟨60,0,by unfold plan; omega⟩,⟨0,60,by unfold plan; omega⟩,?_⟩
  rintro ⟨x,y,⟨_,_,h⟩,u,v⟩
  omega

theorem foresight : (∀ y : Bool, ∃ x : Bool, x = y) ∧
    ¬(∃ x : Bool, ∀ y : Bool, x = y) := by
  refine ⟨fun y => ⟨y,rfl⟩,?_⟩
  rintro ⟨x,h⟩
  exact Bool.false_ne_true ((h false).symm.trans (h true))

#print axioms cutoff
#print axioms leastFunds
#print axioms edges
#print axioms issues
#print axioms route
#print axioms noAccess
#print axioms institutional
#print axioms blocked
#print axioms timing
#print axioms lostDecision
#print axioms books
#print axioms posting
#print axioms competing
#print axioms foresight
end Capacity
