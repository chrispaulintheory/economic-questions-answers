import Std
set_option autoImplicit false

/-!
# Currency Issuer vs. Currency User — Single Self-Contained Lean 4 Formalization

A one-bill model of a dollar issuer and a euro user. The U.S. can create dollar
reserves and change domestic law without foreign approval. Greece cannot supply
euros on its own authority or unilaterally change Article 123.

The model assumes any size of liquidity credit when enabled, and willing buyers
at par up to available reserves when active. These are permissions, not predictions
about auctions. Only adoption is timed. Congress denotes completed domestic action.
The original Path starts at zero reserves. FundedPath varies opening reserves.
-/

namespace CurrencyIssuerVsUser

/-- Double-entry balance-sheet coordinates for Treasury, central bank, banking/dealer
sector, and payee before and through settlement of a fixed domestic-currency bill `p`. -/
structure Book where
  tga : Nat        -- Treasury General Account (spendable cash at central bank)
  reserves : Nat   -- Commercial bank / primary dealer reserve balances at central bank
  cbCredit : Nat   -- Central bank credit owed by the banking sector
  privDebt : Nat   -- Treasury securities purchased by primary dealers / private market
  directAdv : Nat  -- Direct central-bank advance to Treasury
  payeeDep : Nat   -- Final bank deposit credited to the payee
  openClaim : Bool -- True while the contractual bill `p` remains unpaid

def initial (b : Nat) : Book := ⟨b, 0, 0, 0, 0, 0, true⟩

/-- All four double-entry conservation equations:
1. Treasury cash + settled payment = opening cash + private bond proceeds + direct advance
2. Central bank assets + opening Treasury cash = Treasury cash + bank reserves
3. Bank/dealer assets (reserves + Treasury bonds) = central bank credit + payee deposits
4. Payee deposit + remaining open claim = bill `p` -/
def Balanced (s : Book) (p b : Nat) : Prop :=
  s.tga + s.payeeDep = b + s.privDebt + s.directAdv ∧
  s.cbCredit + s.directAdv + b = s.tga + s.reserves ∧
  s.reserves + s.privDebt = s.cbCredit + s.payeeDep ∧
  s.payeeDep + (if s.openClaim then p else 0) = p

/-- Unanimous timely adoption of a direct-advance authorization by every required authority
within remaining deadline slack `slack`. `answer a = some t` means actor `a` consents at
time `t`; `none` means actor `a` never consents. -/
def Adopted {Actor : Type} (required : List Actor) (answer : Actor → Option Nat)
    (slack : Nat) : Prop :=
  ∀ a ∈ required, ∃ t, answer a = some t ∧ t ≤ slack

/-- Institutional regime separating currency-issuance powers, dealer intermediation,
and legal authority over direct central-bank advances. -/
structure Regime (Actor : Type) where
  canCreateReserves : Bool
  dealersActive : Bool
  required : List Actor
  answer : Actor → Option Nat
  slack : Nat
  cap : Nat

/-- Executable double-entry payment transitions under regime `r`. -/
inductive Step {Actor : Type} (r : Regime Actor) (p : Nat) : Book → Book → Prop where
  /-- Central bank injects `n` units of reserves against bank borrowing.
  Leaves Treasury's `tga` unchanged. -/
  | cbInject (s : Book) (n : Nat) (issuer : r.canCreateReserves = true) :
      Step r p s { s with reserves := s.reserves + n, cbCredit := s.cbCredit + n }
  /-- Primary dealers / private investors purchase `n` units of Treasury securities using
  existing bank reserves, crediting `tga` while the bill is open. -/
  | dealerBuy (s : Book) (n : Nat)
      (active : r.dealersActive = true)
      (pending : s.openClaim = true)
      (hasReserves : n ≤ s.reserves) :
      Step r p s { s with reserves := s.reserves - n, tga := s.tga + n, privDebt := s.privDebt + n }
  /-- Direct central-bank advance of `n` units to Treasury, gated by timely legal adoption
  and statutory cap `r.cap`. -/
  | directAdvance (s : Book) (n : Nat)
      (adopted : Adopted r.required r.answer r.slack)
      (capped : n ≤ r.cap)
      (fresh : s.directAdv = 0)
      (pending : s.openClaim = true) :
      Step r p s { s with tga := s.tga + n, directAdv := n }
  /-- Treasury settles the full indivisible bill `p` from `tga`, transferring reserves to
  the payee's bank and crediting the payee's deposit. -/
  | settle (s : Book)
      (pending : s.openClaim = true)
      (funds : p ≤ s.tga) :
      Step r p s
        { s with tga := s.tga - p, reserves := s.reserves + p,
                 payeeDep := s.payeeDep + p, openClaim := false }

inductive Path {Actor : Type} (r : Regime Actor) (p b : Nat) : Book → Prop where
  | start : Path r p b (initial b)
  | next {s t : Book} : Path r p b s → Step r p s t → Path r p b t

def Paid (s : Book) (p : Nat) : Prop :=
  s.openClaim = false ∧ s.payeeDep = p

def CanExecute {Actor : Type} (r : Regime Actor) (b p : Nat) : Prop :=
  ∃ s, Path r p b s ∧ Paid s p

/-- Every reachable state preserves all four double-entry accounting identities. -/
theorem books_balanced {Actor : Type} {r : Regime Actor} {p b : Nat} {s : Book}
    (h : Path r p b s) : Balanced s p b := by
  induction h with
  | start => simp [Balanced, initial]
  | next _ st ih =>
    unfold Balanced at *
    cases st with
    | cbInject _ _ => simp only; omega
    | dealerBuy _ _ _ hasRes => simp only; omega
    | directAdvance _ _ _ _ _ => simp only; omega
    | settle pending funds =>
      simp [pending] at ih ⊢
      omega

/-- Any direct central-bank advance on a reachable path is either zero or backed by
timely legal adoption and bounded by `r.cap`. -/
theorem direct_advance_bound {Actor : Type} {r : Regime Actor} {p b : Nat} {s : Book}
    (h : Path r p b s) :
    s.directAdv = 0 ∨ (Adopted r.required r.answer r.slack ∧ s.directAdv ≤ r.cap) := by
  induction h with
  | start => exact Or.inl rfl
  | next _ st ih =>
    cases st with
    | cbInject => exact ih
    | dealerBuy => exact ih
    | directAdvance _ hAd hCap _ _ => exact Or.inr ⟨hAd, hCap⟩
    | settle => exact ih

/-- Without sovereign reserve creation, central-bank credit stays zero on every path. -/
theorem no_cb_credit_without_issuer {Actor : Type} {r : Regime Actor} {p b : Nat} {s : Book}
    (hNo : r.canCreateReserves = false) (h : Path r p b s) : s.cbCredit = 0 := by
  induction h with
  | start => rfl
  | next _ st ih =>
    cases st with
    | cbInject _ hi => simp [hNo] at hi
    | dealerBuy => exact ih
    | directAdvance => exact ih
    | settle => exact ih

/-- Without both reserve creation and active dealers, no positive private bond proceeds
can accumulate on a balanced path starting from zero initial bank reserves. -/
theorem no_priv_debt_without_channel {Actor : Type} {r : Regime Actor} {p b : Nat} {s : Book}
    (hNo : ¬(r.canCreateReserves = true ∧ r.dealersActive = true))
    (h : Path r p b s) : s.privDebt = 0 := by
  induction h with
  | start => rfl
  | next path st ih =>
    cases st with
    | cbInject => exact ih
    | dealerBuy n active pending hasRes =>
      have hNotIssuer : r.canCreateReserves = false := by
        cases hc : r.canCreateReserves
        · rfl
        · exact False.elim (hNo ⟨hc, active⟩)
      have hBal := books_balanced path
      have hCb := no_cb_credit_without_issuer hNotIssuer path
      unfold Balanced at hBal
      simp [pending] at hBal
      have hn : n = 0 := by omega
      simp [ih, hn]
    | directAdvance => exact ih
    | settle => exact ih

/-- Exact necessary-and-sufficient characterization of balanced payment execution.
A bill `p` can be paid from opening cash `b` if and only if:
  (1) cash on hand suffices (`p ≤ b`), OR
  (2) the issuer's central-bank liquidity + active dealer channel is open, OR
  (3) direct central-bank advances are timely adopted with a cap covering the gap. -/
theorem canExecute_iff {Actor : Type} (r : Regime Actor) (b p : Nat) :
    CanExecute r b p ↔
      p ≤ b ∨
      (r.canCreateReserves = true ∧ r.dealersActive = true) ∨
      (Adopted r.required r.answer r.slack ∧ p ≤ b + r.cap) := by
  constructor
  · rintro ⟨s, path, _, dep⟩
    by_cases hChan : r.canCreateReserves = true ∧ r.dealersActive = true
    · exact Or.inr (Or.inl hChan)
    · have hBal := books_balanced path
      have hPriv := no_priv_debt_without_channel hChan path
      have hAdv := direct_advance_bound path
      have eq1 : s.tga + s.payeeDep = b + s.privDebt + s.directAdv := hBal.1
      rcases hAdv with hZero | ⟨hAd, hCap⟩
      · exact Or.inl (by omega)
      · exact Or.inr (Or.inr ⟨hAd, by omega⟩)
  · rintro (hCash | ⟨hIssuer, hDealers⟩ | ⟨hAd, hWithin⟩)
    · exact ⟨_, .next .start (.settle _ rfl hCash), rfl, by simp [initial]⟩
    · let b1 : Book := { initial b with reserves := p - b, cbCredit := p - b }
      let b2 : Book := { b1 with reserves := 0, tga := b + (p - b), privDebt := p - b }
      have s1 : Step r p (initial b) b1 := by
        simpa [b1, initial] using Step.cbInject (r := r) (p := p) (initial b) (p - b) hIssuer
      have p1 : Path r p b b1 := Path.next Path.start s1
      have s2 : Step r p b1 b2 := by
        simpa [b1, b2, initial] using
          Step.dealerBuy (r := r) (p := p) b1 (p - b) hDealers rfl (by simp [b1])
      have p2 : Path r p b b2 := Path.next p1 s2
      have s3 := Step.settle (r := r) (p := p) b2 rfl (by simp [b2]; omega)
      exact ⟨_, Path.next p2 s3, rfl, by simp [b2, b1, initial]⟩
    · let b1 : Book := { initial b with tga := b + (p - b), directAdv := p - b }
      have s1 : Step r p (initial b) b1 := by
        simpa [b1, initial] using
          Step.directAdvance (r := r) (p := p) (initial b) (p - b) hAd (by omega) rfl rfl
      have p1 : Path r p b b1 := Path.next Path.start s1
      have s2 := Step.settle (r := r) (p := p) b1 rfl (by simp [b1]; omega)
      exact ⟨_, Path.next p1 s2, rfl, by simp [b1, initial]⟩

/-- Bank reserves alone do not credit Treasury's account: if opening cash is short,
private dealers are absent, and direct advances are unauthorized, even a sovereign
currency issuer fails to pay under that standing rule. -/
theorem reserves_alone_insufficient {Actor : Type} (r : Regime Actor) (b p : Nat)
    (hShort : b < p) (hNoDealers : r.dealersActive = false)
    (hNoDirect : ¬(Adopted r.required r.answer r.slack ∧ p ≤ b + r.cap)) :
    ¬CanExecute r b p := by
  rw [canExecute_iff]
  simp [hNoDealers, hNoDirect]
  omega

/-- Exact external-veto characterization when private buyers have fled (`dealersActive = false`):
removing an outside veto (`outsider :: inside` → `inside`) flips payment from impossible to
possible if and only if cash is short, the facility cap covers the gap, domestic authorities
consent in time, and the outsider does not. -/
theorem veto_flips_outcome {Actor : Type}
    (canRes : Bool) (inside : List Actor) (outsider : Actor)
    (answer : Actor → Option Nat) (slack cap b p : Nat) :
    (CanExecute ⟨canRes, false, inside, answer, slack, cap⟩ b p ∧
     ¬CanExecute ⟨canRes, false, outsider :: inside, answer, slack, cap⟩ b p) ↔
    b < p ∧ p ≤ b + cap ∧ Adopted inside answer slack ∧
      ¬∃ t, answer outsider = some t ∧ t ≤ slack := by
  have split : Adopted (outsider :: inside) answer slack ↔
      (∃ t, answer outsider = some t ∧ t ≤ slack) ∧ Adopted inside answer slack := by
    simp [Adopted]
  rw [canExecute_iff, canExecute_iff]
  simp only [Bool.false_eq_true, and_false, false_or, split]
  constructor
  · rintro ⟨yes, no⟩
    have hShort : b < p := Nat.lt_of_not_le fun h => no (Or.inl h)
    rcases yes with hCash | ⟨hIn, hCap⟩
    · omega
    · exact ⟨hShort, hCap, hIn, fun hOut => no (Or.inr ⟨⟨hOut, hIn⟩, hCap⟩)⟩
  · rintro ⟨hShort, hCap, hIn, hNoOut⟩
    refine ⟨Or.inr ⟨hIn, hCap⟩, ?_⟩
    rintro (hCash | ⟨⟨hOut, _⟩, _⟩)
    · omega
    · exact hNoOut hOut

/-! ### Concrete Institutional Witnesses (2011 U.S. vs. Greece) -/

def domesticOnlyAnswer (a : String) : Option Nat :=
  if a = "congress" then some 1 else none

def externalRefusalAnswer (a : String) : Option Nat :=
  if a = "home" then some 1 else none

/-- **2011 U.S. Standing Regime (Federal Reserve Act §14(b)):**
Direct Fed-to-Treasury purchases are banned (`cap = 0`), but the Fed can create dollar
reserves (`canCreateReserves = true`) and primary dealers intermediate auctions
(`dealersActive = true`). -/
def us2011Standing : Regime String :=
  ⟨true, true, ["congress"], fun _ => none, 0, 0⟩

/-- **U.S. Fallback Regime (Every Private Buyer Vanishes):**
`dealersActive = false`, but Congress holds unilateral domestic authority (`["congress"]`)
with no external treaty veto. -/
def usFallbackNoBuyers : Regime String :=
  ⟨true, false, ["congress"], domesticOnlyAnswer, 1, 100⟩

/-- **Greece Currency-User Regime (TFEU Art. 123):**
No unilateral reserve creation (`canCreateReserves = false`), private buyers fled
(`dealersActive = false`), and direct central-bank financing requires external treaty
consent (`"eu_treaty"`) which is refused. -/
def greeceUserWall : Regime String :=
  ⟨false, false, ["eu_treaty", "home"], externalRefusalAnswer, 1, 100⟩

/-- **Theorem 1 (Stylized U.S. channel):** Even with direct Fed-to-Treasury lending
banned (`cap = 0`), the assumed liquidity and purchase channel clears *every* finite dollar
bill `p` from *any* opening cash `b` on balanced double-entry books. -/
theorem us_clears_under_2011_law (b p : Nat) :
    CanExecute us2011Standing b p ∧
    (∀ s, Path us2011Standing p b s → Balanced s p b) := by
  refine ⟨?_, fun _ hs => books_balanced hs⟩
  rw [canExecute_iff]
  exact Or.inr (Or.inl ⟨rfl, rfl⟩)

/-- **Theorem 2 (U.S. Fallback vs. Greece Wall):** Even if every private bond buyer and
primary dealer vanishes (`dealersActive = false`), the model assumes timely U.S. action and pays a 100-unit bill
from 20 opening cash via unilateral domestic legislation on balanced books, whereas
Greece hits an impassable funding wall when external consent is refused. -/
theorem issuer_fallback_vs_user_wall :
    (∃ s, Path usFallbackNoBuyers 100 20 s ∧ Paid s 100 ∧ Balanced s 100 20 ∧
      s.tga = 0 ∧ s.directAdv = 80 ∧ s.reserves = 100 ∧ s.payeeDep = 100) ∧
    ¬CanExecute greeceUserWall 20 100 ∧
    (∀ s, Path greeceUserWall 100 20 s → Balanced s 100 20) := by
  have hAd : Adopted usFallbackNoBuyers.required usFallbackNoBuyers.answer
      usFallbackNoBuyers.slack := by
    intro a ha
    simp only [usFallbackNoBuyers, List.mem_cons, List.not_mem_nil, or_false] at ha
    subst ha
    exact ⟨1, rfl, by simp [usFallbackNoBuyers]⟩
  have s1 := Step.directAdvance (r := usFallbackNoBuyers) (p := 100) (initial 20) 80
    hAd (by simp [usFallbackNoBuyers]) rfl rfl
  have pDone := Path.next (Path.next Path.start s1)
    (Step.settle (r := usFallbackNoBuyers) (p := 100) _ rfl (by simp [initial]))
  refine ⟨⟨_, pDone, ⟨rfl, by simp [initial]⟩, books_balanced pDone,
    by simp [initial], rfl, by simp [initial], by simp [initial]⟩, ?_, fun _ hs => books_balanced hs⟩
  rw [canExecute_iff]
  simp [greeceUserWall, Adopted, externalRefusalAnswer]

/-- **Theorem 3 (Honest Self-Imposed Limits & External Rescue):**
1. A domestic legislature that acts too late (`t = 2 > slack = 1`) still misses the bill.
2. A binding statutory cap (`cap = 5`, cf. the 1942–1981 $5B §14(b) cap) still fails an 80 gap.
3. Timely authorization of a hypothetical direct facility enables payment. The legacy
   actor label "ecb_omt" is an opaque name. Actual OMT concerns secondary markets. -/
theorem institutional_boundaries :
    ¬CanExecute ⟨true, false, ["congress"], fun _ => some 2, 1, 100⟩ 20 100 ∧
    ¬CanExecute ⟨true, false, ([] : List String), fun _ => none, 0, 5⟩ 20 100 ∧
    CanExecute ⟨false, false, ["ecb_omt", "home"], fun _ => some 1, 1, 100⟩ 20 100 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [canExecute_iff]; simp [Adopted]
  · rw [canExecute_iff]; simp [Adopted]
  · rw [canExecute_iff]; right; right; simp [Adopted]

/-! ### Opening bank reserves

The opening asset r0 has matching legacy central-bank credit outstanding past settlement.
Only the opening book changes. A single indivisible bill prevents recycling the payment
itself into earlier purchases. An active buyer can take any amount it can settle. -/
def funded (b r0 : Nat) : Book :=
  { initial b with reserves := r0, cbCredit := r0 }

inductive FundedPath {Actor : Type} (r : Regime Actor) (p b r0 : Nat) : Book → Prop where
  | start : FundedPath r p b r0 (funded b r0)
  | next {s t : Book} : FundedPath r p b r0 s → Step r p s t → FundedPath r p b r0 t

def FundedPayment {Actor : Type} (r : Regime Actor) (b p r0 : Nat) : Prop :=
  ∃ s, FundedPath r p b r0 s ∧ Paid s p

/-- Accounting, available private funds and the original cap all hold on the same path. -/
theorem funded_invariants {Actor : Type} {r : Regime Actor} {p b r0 : Nat} {s : Book}
    (h : FundedPath r p b r0 s) :
    Balanced s p b ∧ (r.canCreateReserves = false → s.cbCredit = r0) ∧
    (r.dealersActive = false → s.privDebt = 0) ∧
    (r.canCreateReserves = false → s.privDebt ≤ r0) ∧
    (s.directAdv = 0 ∨ (Adopted r.required r.answer r.slack ∧ s.directAdv ≤ r.cap)) := by
  induction h with
  | start => simp [Balanced, funded, initial, Nat.add_comm]
  | next _ st ih =>
    obtain ⟨bal, credit, inactive, limit, adv⟩ := ih
    unfold Balanced at *
    cases st with
    | cbInject n issuer =>
      exact ⟨by simp only; omega, by simp [issuer], inactive, by simp [issuer], adv⟩
    | dealerBuy n active pending enough =>
      refine ⟨by simp only; omega, credit, by simp [active], ?_, adv⟩
      intro no
      have := credit no
      simp [pending] at bal
      simp only
      omega
    | directAdvance n yes bound fresh pending =>
      exact ⟨by simp only; omega, credit, inactive, limit, Or.inr ⟨yes, bound⟩⟩
    | settle pending enough =>
      exact ⟨by simp [pending] at bal ⊢; omega, credit, inactive, limit, adv⟩

/-- Without new reserves or usable advances, only an active buyer can mobilize r0. -/
theorem user_payment_iff {Actor : Type} (r : Regime Actor) (b p r0 : Nat)
    (no : r.canCreateReserves = false)
    (blocked : ¬Adopted r.required r.answer r.slack ∨ r.cap = 0) :
    FundedPayment r b p r0 ↔ p ≤ b ∨ (r.dealersActive = true ∧ p ≤ b + r0) := by
  constructor
  · rintro ⟨s, path, _, dep⟩
    obtain ⟨⟨cash, _⟩, _, inactive, limit, adv⟩ := funded_invariants path
    have zero : s.directAdv = 0 := by
      rcases adv with z | ⟨yes, bound⟩
      · exact z
      · have := blocked.resolve_left (fun noAd => noAd yes)
        omega
    cases active : r.dealersActive with
    | false => have := inactive active; left; omega
    | true => have := limit no; exact Or.inr ⟨rfl, by omega⟩
  · rintro (enough | ⟨active, enough⟩)
    · exact ⟨_, .next .start (.settle _ rfl enough), rfl, by simp [funded, initial]⟩
    · have buy := Step.dealerBuy (r := r) (p := p) (funded b r0) (p - b) active rfl
        (by simp [funded]; omega)
      refine ⟨_, .next (.next .start buy) (.settle _ rfl ?_), rfl, ?_⟩
      · simp [funded, initial]; omega
      · simp [funded, initial]

theorem reserve_boundary :
    let user := { greeceUserWall with dealersActive := true }
    ¬FundedPayment user 20 100 79 ∧ FundedPayment user 20 100 80 ∧
    ¬FundedPayment greeceUserWall 20 100 80 := by
  have refused : ¬Adopted greeceUserWall.required greeceUserWall.answer greeceUserWall.slack := by
    simp [greeceUserWall, Adopted, externalRefusalAnswer]
  intro userReg
  rw [user_payment_iff userReg 20 100 79 rfl (.inl refused),
             user_payment_iff userReg 20 100 80 rfl (.inl refused),
             user_payment_iff greeceUserWall 20 100 80 rfl (.inl refused)]
  decide

#print axioms funded_invariants
#print axioms user_payment_iff
#print axioms reserve_boundary

#print axioms books_balanced
#print axioms direct_advance_bound
#print axioms no_cb_credit_without_issuer
#print axioms no_priv_debt_without_channel
#print axioms canExecute_iff
#print axioms reserves_alone_insufficient
#print axioms veto_flips_outcome
#print axioms us_clears_under_2011_law
#print axioms issuer_fallback_vs_user_wall
#print axioms institutional_boundaries

end CurrencyIssuerVsUser
