import Std
import Capacity
set_option autoImplicit false

/-! Rule-change governance and external vetoes for Investigation 012.
`b` = Treasury funds, `p` = bill, `cap` = size of the new advance facility.
`answer a = some t` means actor `a` consents at time `t`; `none` means never.
Legal rules, statutory caps and response times are assumptions, not results.
Connects `CanPay` to `Capacity.Feasible` and to a capped, governance-gated
ledger transition system on `Capacity.Book` preserving `Capacity.Balanced`. -/
namespace RuleChange

variable {Actor : Type}

def Adopted (required : List Actor) (answer : Actor → Option Nat) (slack : Nat) : Prop :=
  ∀ a ∈ required, ∃ t, answer a = some t ∧ t ≤ slack

def CanPay (required : List Actor) (answer : Actor → Option Nat)
    (slack cap b p : Nat) : Prop :=
  p ≤ b ∨ (Adopted required answer slack ∧ p ≤ b + cap)

/-- Removing a required consent never removes the ability to pay, all else equal. -/
theorem fewerVetoes {small large : List Actor} (h : ∀ a ∈ small, a ∈ large)
    (answer : Actor → Option Nat) (slack cap b p : Nat) :
    CanPay large answer slack cap b p → CanPay small answer slack cap b p := by
  rintro (funded | ⟨ok, within⟩)
  · exact Or.inl funded
  · exact Or.inr ⟨fun a ha => ok a (h a ha), within⟩

/-- An outside veto changes the outcome exactly when the bill needs the facility,
fits under its cap, insiders consent in time and the outsider does not. -/
theorem vetoMatters (inside : List Actor) (outsider : Actor)
    (answer : Actor → Option Nat) (slack cap b p : Nat) :
    (CanPay inside answer slack cap b p ∧
      ¬CanPay (outsider :: inside) answer slack cap b p) ↔
    b < p ∧ p ≤ b + cap ∧ Adopted inside answer slack ∧
      ¬∃ t, answer outsider = some t ∧ t ≤ slack := by
  have split : Adopted (outsider :: inside) answer slack ↔
      (∃ t, answer outsider = some t ∧ t ≤ slack) ∧ Adopted inside answer slack := by
    simp [Adopted]
  unfold CanPay
  rw [split]
  constructor
  · rintro ⟨yes, no⟩
    have short : b < p := Nat.lt_of_not_le fun h => no (Or.inl h)
    rcases yes with funded | ⟨ok, within⟩
    · omega
    · exact ⟨short, within, ok, fun x => no (Or.inr ⟨⟨x, ok⟩, within⟩)⟩
  · rintro ⟨short, within, ok, late⟩
    refine ⟨Or.inr ⟨ok, within⟩, ?_⟩
    rintro (funded | ⟨⟨x, _⟩, _⟩)
    · omega
    · exact late x

/-- Home control is not enough: a late legislature still misses the bill. -/
theorem notSufficient :
    ¬CanPay ["congress"] (fun _ => some 2) 1 100 20 100 := by
  simp [CanPay, Adopted]

/-- Nor is it necessary: with timely outside consent, the bill is paid. -/
theorem notNecessary :
    CanPay ["home", "outside"] (fun _ => some 1) 1 100 20 100 := by
  simp [CanPay, Adopted]

/-- A capped facility cannot cover every shortfall, however fast it is adopted. -/
theorem capBinds :
    ¬CanPay ([] : List String) (fun _ => none) 0 5 20 100 := by
  simp [CanPay]

def refusalAnswer (a : String) : Option Nat :=
  if a = "home" then some 1 else none

/-- Non-vacuity witness for `vetoMatters`: domestic consent arrives on time,
the outside actor refuses, and the shortfall fits within the facility cap. -/
theorem vetoWitness :
    CanPay ["home"] refusalAnswer 1 100 20 100 ∧
    ¬CanPay ("outside" :: ["home"]) refusalAnswer 1 100 20 100 := by
  rw [vetoMatters]
  refine ⟨by omega, by omega, ?_, ?_⟩
  · intro a ha
    simp only [List.mem_cons, List.not_mem_nil, or_false] at ha
    subst ha
    exact ⟨1, rfl, by omega⟩
  · rintro ⟨t, ht, _⟩
    simp [refusalAnswer] at ht

/-- Exact bridge between rule-change payment capacity and `Capacity.Feasible`:
without adoption the effective funding limit is `0`; with timely adoption it is `cap`. -/
theorem canPay_iff_feasible (required : List Actor) (answer : Actor → Option Nat)
    (slack cap b p : Nat) :
    CanPay required answer slack cap b p ↔
    Capacity.Feasible b p 0 ∨ (Adopted required answer slack ∧ Capacity.Feasible b p cap) := by
  simp [CanPay, Capacity.cutoff]

/-- Governance parameters for adopting a capped central-bank advance facility
within the remaining deadline slack after reserving settlement execution. -/
structure Governance (Actor : Type) where
  required : List Actor
  answer : Actor → Option Nat
  slack : Nat
  cap : Nat

/-- Ledger transitions on `Capacity.Book` under governance-gated, capped fiscal
advances. Private bank reserve issuance remains unconstrained, as in `Capacity.Step`. -/
inductive CappedStep {Actor : Type} (g : Governance Actor) (p : Nat) :
    Capacity.Book → Capacity.Book → Prop where
  | issue (s : Capacity.Book) (n : Nat) :
      CappedStep g p s {s with reserves := s.reserves + n, privateLoan := s.privateLoan + n}
  | draw (s : Capacity.Book) (n : Nat)
      (adopted : Adopted g.required g.answer g.slack)
      (capped : n ≤ g.cap)
      (fresh : s.advance = 0)
      (pending : s.openClaim = true) :
      CappedStep g p s {s with cash := s.cash + n, advance := n}
  | settle (s : Capacity.Book) (pending : s.openClaim = true) (funds : p ≤ s.cash) :
      CappedStep g p s
        {s with cash := s.cash - p, reserves := s.reserves + p,
                deposit := s.deposit + p, openClaim := false}

inductive CappedPath {Actor : Type} (g : Governance Actor) (p b : Nat) :
    Capacity.Book → Prop where
  | start : CappedPath g p b (Capacity.initial b)
  | next {s t : Capacity.Book} :
      CappedPath g p b s → CappedStep g p s t → CappedPath g p b t

def CanExecute {Actor : Type} (g : Governance Actor) (b p : Nat) : Prop :=
  ∃ s, CappedPath g p b s ∧ Capacity.Paid s p

/-- Central-bank reserve issuance against bank loans remains unrestricted under
every governance configuration, independent of fiscal rule-change consent. -/
theorem cappedIssues {Actor : Type} (g : Governance Actor) (p n : Nat) (s : Capacity.Book) :
    ∃ t, CappedStep g p s t ∧ t.reserves = s.reserves + n ∧ t.privateLoan = s.privateLoan + n := by
  exact ⟨_, .issue s n, rfl, rfl⟩

/-- Every reachable state along a governance-gated, capped ledger path preserves
all four double-entry balance equations of `Capacity.Balanced`. -/
theorem cappedBooks {Actor : Type} {g : Governance Actor} {p b : Nat} {s : Capacity.Book}
    (h : CappedPath g p b s) : Capacity.Balanced s p b := by
  induction h with
  | start => simp [Capacity.Balanced, Capacity.initial]
  | next _ st ih =>
    unfold Capacity.Balanced at *
    cases st with
    | issue => simp only; omega
    | draw _ _ _ _ _ => simp only; omega
    | settle pending _ => simp [pending] at ih ⊢; omega

/-- Any fiscal advance recorded on a reachable `CappedPath` is either zero or
backed by timely rule-change adoption and bounded by `g.cap`. -/
theorem cappedAdvanceBound {Actor : Type} {g : Governance Actor} {p b : Nat} {s : Capacity.Book}
    (h : CappedPath g p b s) :
    s.advance = 0 ∨ (Adopted g.required g.answer g.slack ∧ s.advance ≤ g.cap) := by
  induction h with
  | start => exact Or.inl rfl
  | next _ st ih =>
    cases st with
    | issue => exact ih
    | draw _ hAd hCap _ _ => exact Or.inr ⟨hAd, hCap⟩
    | settle => exact ih

/-- Balanced ledger payment execution under governance `g` is equivalent to `CanPay`.
Necessity follows from double-entry conservation (`cappedBooks`) and the advance
bound (`cappedAdvanceBound`); sufficiency constructs the explicit draw-and-settle path. -/
theorem execute_iff_canPay {Actor : Type} (g : Governance Actor) (b p : Nat) :
    CanExecute g b p ↔ CanPay g.required g.answer g.slack g.cap b p := by
  constructor
  · rintro ⟨s, path, _, dep⟩
    have bal := cappedBooks path
    have adv := cappedAdvanceBound path
    have eqCash : s.cash + s.deposit = b + s.advance := bal.1
    rcases adv with zero | ⟨hAd, hCap⟩
    · exact Or.inl (by omega)
    · exact Or.inr ⟨hAd, by omega⟩
  · rintro (funded | ⟨hAd, within⟩)
    · exact ⟨_, .next .start (.settle _ rfl funded), rfl, by simp [Capacity.initial]⟩
    · have stepDraw := CappedStep.draw (g := g) (p := p) (Capacity.initial b) (p - b)
        hAd (by omega) rfl rfl
      exact ⟨_, .next (.next .start stepDraw)
        (.settle _ rfl (by simp [Capacity.initial]; omega)), rfl, by simp [Capacity.initial]⟩

def govHome : Governance String := ⟨["home"], refusalAnswer, 1, 100⟩
def govExternal : Governance String := ⟨"outside" :: ["home"], refusalAnswer, 1, 100⟩

/-- Concrete balanced execution contrast: with domestic-only governance, Treasury
adopts the facility, draws 80, and settles 100 on balanced books; adding a refusing
outsider blocks execution while books remain balanced and bank issuance unrestricted. -/
theorem balancedVetoExecution :
    (∃ s, CappedPath govHome 100 20 s ∧ Capacity.Paid s 100 ∧ Capacity.Balanced s 100 20 ∧
      s.cash = 0 ∧ s.advance = 80 ∧ s.reserves = 100 ∧ s.deposit = 100) ∧
    ¬CanExecute govExternal 20 100 ∧
    (∀ s, CappedPath govExternal 100 20 s → Capacity.Balanced s 100 20) := by
  have hAd : Adopted govHome.required govHome.answer govHome.slack := by
    intro a ha
    simp only [govHome, List.mem_cons, List.not_mem_nil, or_false] at ha
    subst ha
    exact ⟨1, rfl, by simp [govHome]⟩
  have sDraw := CappedStep.draw (g := govHome) (p := 100) (Capacity.initial 20) 80
    hAd (by simp [govHome]) rfl rfl
  have pDone := CappedPath.next (CappedPath.next CappedPath.start sDraw)
    (CappedStep.settle _ rfl (by simp [Capacity.initial]))
  refine ⟨⟨_, pDone, ⟨rfl, by simp [Capacity.initial]⟩, cappedBooks pDone,
    by simp [Capacity.initial], rfl, by simp [Capacity.initial], by simp [Capacity.initial]⟩, ?_, ?_⟩
  · rw [execute_iff_canPay]
    exact vetoWitness.2
  · intro s hs
    exact cappedBooks hs

#print axioms fewerVetoes
#print axioms vetoMatters
#print axioms notSufficient
#print axioms notNecessary
#print axioms capBinds
#print axioms vetoWitness
#print axioms canPay_iff_feasible
#print axioms cappedIssues
#print axioms cappedBooks
#print axioms cappedAdvanceBound
#print axioms execute_iff_canPay
#print axioms balancedVetoExecution
end RuleChange
