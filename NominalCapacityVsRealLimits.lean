import Std
set_option autoImplicit false

/-!
# Nominal Payment Capacity vs. Real Resource Limits (Coupled Model)

A standalone Lean 4 formalization dissecting two claims polled by the
Clark Center / IGM US Economic Experts Panel on March 13, 2019:

  - **Poll Statement 1 (verbatim):** "Countries that borrow in their own
    currency should not worry about government deficits because they can
    always create money to finance their debt."
  - **Poll Statement 2 (verbatim):** "Countries that borrow in their own
    currency can finance as much real government spending as they want by
    creating money."

## Model structure

A single coupled `Economy` connects nominal financing, fiscal demand, prices,
and real resources through shared variables:
  1. **Financing:** opening pre-tax `cash`, `tax` receipts (not double-counted
     in `cash`), `marketBid`, and permitted currency issuance (`unrestricted`
     or `capped limit`) fund `govNom`.
  2. **Fiscal demand:** `privNom` satisfies
     `privNom * mpcDen = mpcDen * privAuto - mpcNum * tax`, and total nominal
     demand is `govNom + privNom`.
  3. **Real-resource & price clearing:** `govNom = price * govReal` and
     `privNom = price * privReal` with `price > 0`, subject to the real
     resource bound `privReal + govReal ≤ realOutput + netImports`.
  4. **Excess demand:** `basePrice * (realOutput + netImports) < govNom + privNom`
     (nominal spending exceeds available real resources valued at `basePrice`).

## What Lean proves here (and what it does not)

  - **Financing regimes:** `unrestricted` issuance funds any finite nominal
    schedule (even with zero tax and zero market bids). `capped limit` funds
    `govNom` *if and only if* `govNom ≤ cash + tax + marketBid + limit`; a
    balanced budget (`govNom ≤ tax`) is fundable even at `limit = 0`, whereas
    breaching the bound causes payment failure.
  - **Excess demand forces `price > basePrice`:** because nominal spending
    equals `price * (privReal + govReal)` and real purchases cannot exceed
    `realOutput + netImports`, spending above `basePrice * (realOutput + netImports)`
    mathematically forces `basePrice < price`.
  - **Real ceiling & crowding out:** even under `unrestricted` issuance,
    `govReal ≤ realOutput + netImports` (and `govReal ≤ realOutput` when
    `netImports = 0`). At full utilization of fixed real resources, higher
    `govReal` requires lower `privReal`.
  - **Demand comparative statics:** raising `govNom` raises total nominal
    demand; lowering `tax` raises total nominal demand when `0 < mpcNum`; and
    a balanced-budget expansion (`govNom = tax > 0`) raises first-round nominal
    demand above `privAuto` when `mpcNum < mpcDen` (no income-feedback
    multiplier is modeled).
  - **4-cell independence & supply shock:** within this model class, all four
    combinations of `(GovFundable / ¬GovFundable)` × `(WithinCapacity / ExcessDemand)`
    are inhabited, and a drop in `realOutput` alone (with unchanged `govNom`,
    `tax`, and `privAuto`) moves a within-capacity economy into `ExcessDemand`
    with `basePrice < price`.

**Out of scope:** "Should not worry" in Poll Statement 1 is normative; whether
any actual government satisfies `unrestricted` is institutional/empirical; and
dynamic expectations, income multipliers, policy lags, and exchange-rate
effects on `netImports` are not modeled.

Uses Lean 4 core (`Std`) only — zero Mathlib, zero `sorry`, zero custom axioms.
-/

namespace NominalCapacityVsRealLimits

/-! ## Part 1: Financing Regimes (Unrestricted vs. Capped Issuance) -/

/-- Institutional rule governing how much new currency can be created to cover
a nominal funding shortfall. -/
inductive IssuanceRegime where
  | unrestricted
  | capped (limit : Nat)
  deriving DecidableEq, Repr

/-- Whether `issued` units of new currency are permitted under `regime`. -/
def Permitted (regime : IssuanceRegime) (issued : Nat) : Prop :=
  match regime with
  | .unrestricted => True
  | .capped limit => issued ≤ limit

/-- A single nominal bill is fundable if some permitted issuance covers the gap
beyond opening pre-tax `cash`, `tax` receipts, and `market` bids. -/
def CanFund (regime : IssuanceRegime) (cash tax bill market : Nat) : Prop :=
  ∃ issued : Nat, Permitted regime issued ∧ bill ≤ cash + tax + market + issued

/-- Exact shortfall-covering issuance under an unrestricted regime. -/
def shortfall (cash tax bill market : Nat) : Nat :=
  bill - (cash + tax + market)

/-- Closing nominal cash after tax receipts, market funding, exact shortfall
issuance, and bill payment. -/
def closing (cash tax bill market : Nat) : Nat :=
  cash + tax + market + shortfall cash tax bill market - bill

/-- Multi-period execution under unrestricted issuance: all `n` bills starting
at date `t` are paid in full in sequence. -/
def ExecutesUnrestricted (tax bill bid : Nat → Nat) : Nat → Nat → Nat → Prop
  | 0, _, _ => True
  | n + 1, t, cash =>
      bill t ≤ cash + tax t + bid t + shortfall cash (tax t) (bill t) (bid t) ∧
      ExecutesUnrestricted tax bill bid n (t + 1) (closing cash (tax t) (bill t) (bid t))

/-- Conditional theorem: under an `unrestricted` issuance regime, any single
nominal bill is fundable regardless of cash, taxes, or market bids. -/
theorem unrestricted_canFund (cash tax bill market : Nat) :
    CanFund .unrestricted cash tax bill market :=
  ⟨shortfall cash tax bill market, trivial, by unfold shortfall; omega⟩

/-- Conditional theorem: under an `unrestricted` issuance regime, every finite
sequence of nominal bills is paid in full, even with zero taxes and zero bids. -/
theorem unrestricted_sequence (tax bill bid : Nat → Nat) (n t cash : Nat) :
    ExecutesUnrestricted tax bill bid n t cash := by
  induction n generalizing t cash with
  | zero => trivial
  | succ n ih =>
      rw [ExecutesUnrestricted]
      exact ⟨by unfold shortfall; omega, ih _ _⟩

/-- Exact necessary and sufficient funding condition under a capped regime. -/
theorem capped_canFund_iff (limit cash tax bill market : Nat) :
    CanFund (.capped limit) cash tax bill market ↔ bill ≤ cash + tax + market + limit := by
  constructor
  · rintro ⟨issued, hPerm, hPay⟩
    dsimp [Permitted] at hPerm
    omega
  · intro hLe
    exact ⟨limit, Nat.le_refl limit, hLe⟩

/-- Even with zero issuance cap, zero opening cash, and zero market bids, a
balanced budget (`bill ≤ tax`) is fundable from tax receipts. -/
theorem capped_balanced_budget_fundable (tax bill : Nat) (hBal : bill ≤ tax) :
    CanFund (.capped 0) 0 tax bill 0 := by
  rw [capped_canFund_iff]
  omega

/-- Counterexample under a binding cap: when market bids are zero and the bill
exceeds `cash + tax + limit`, nominal payment fails. -/
theorem capped_payment_fails_of_breach (limit cash tax bill : Nat)
    (hBreach : cash + tax + limit < bill) :
    ¬ CanFund (.capped limit) cash tax bill 0 := by
  rw [capped_canFund_iff]
  omega


/-! ## Part 2: Unified Coupled Economy -/

/-- A single-period coupled economy sharing one set of fiscal, monetary,
price, and real-resource variables. `cash` is opening pre-tax cash so `tax` is
not double-counted. -/
structure Economy where
  -- Institutional financing side
  regime : IssuanceRegime
  cash : Nat
  marketBid : Nat
  -- Fiscal & private nominal flows
  govNom : Nat
  tax : Nat
  privAuto : Nat
  privNom : Nat
  -- Marginal propensity to consume out of after-tax income: mpcNum / mpcDen
  mpcNum : Nat
  mpcDen : Nat
  mpcDen_pos : 0 < mpcDen
  mpc_le_one : mpcNum ≤ mpcDen
  priv_demand_eq :
    (privNom : Int) * (mpcDen : Int) =
      (mpcDen : Int) * (privAuto : Int) - (mpcNum : Int) * (tax : Int)
  -- Prices and real resources
  basePrice : Nat
  basePrice_pos : 0 < basePrice
  price : Nat
  price_pos : 0 < price
  realOutput : Nat
  netImports : Nat
  privReal : Nat
  govReal : Nat
  -- Nominal-to-real clearing identities and real resource bound
  gov_nom_eq : govNom = price * govReal
  priv_nom_eq : privNom = price * privReal
  real_feasible : privReal + govReal ≤ realOutput + netImports

namespace Economy

/-- Signed nominal fiscal deficit (`govNom - tax`). -/
def deficit (e : Economy) : Int :=
  (e.govNom : Int) - (e.tax : Int)

/-- Total nominal spending / demand (`govNom + privNom`). -/
def totalNomDemand (e : Economy) : Nat :=
  e.govNom + e.privNom

/-- Total available real resources (`realOutput + netImports`). -/
def totalRealResources (e : Economy) : Nat :=
  e.realOutput + e.netImports

/-- Nominal value of total available real resources at `basePrice`. -/
def baseCapacityNom (e : Economy) : Nat :=
  e.basePrice * e.totalRealResources

/-- Excess demand: total nominal spending exceeds available real resources
valued at `basePrice` (both sides in nominal money units). -/
def ExcessDemand (e : Economy) : Prop :=
  e.baseCapacityNom < e.totalNomDemand

/-- Within capacity: total nominal spending does not exceed available real
resources valued at `basePrice`. -/
def WithinCapacity (e : Economy) : Prop :=
  e.totalNomDemand ≤ e.baseCapacityNom

/-- Whether the government can fund `govNom` under its institutional regime
using opening pre-tax `cash`, `tax` receipts, `marketBid`, and permitted
issuance. -/
def GovFundable (e : Economy) : Prop :=
  CanFund e.regime e.cash e.tax e.govNom e.marketBid


/-! ### Core Coupling Theorems: Excess Demand Forces Higher Prices -/

/-- Nominal expenditure equals `price` times total real purchases. -/
theorem totalNomDemand_eq_price_mul_real (e : Economy) :
    e.totalNomDemand = e.price * (e.privReal + e.govReal) := by
  unfold totalNomDemand
  rw [e.gov_nom_eq, e.priv_nom_eq, Nat.mul_add, Nat.add_comm]

/-- Nominal expenditure cannot exceed `price * totalRealResources`. -/
theorem totalNomDemand_le_price_mul_resources (e : Economy) :
    e.totalNomDemand ≤ e.price * e.totalRealResources := by
  rw [e.totalNomDemand_eq_price_mul_real]
  exact Nat.mul_le_mul_left e.price e.real_feasible

/-- Main coupled inflation theorem: if total nominal spending (`govNom + privNom`)
exceeds available real resources valued at `basePrice`, then the clearing
`price` must strictly exceed `basePrice`. -/
theorem excess_demand_implies_price_gt_basePrice (e : Economy)
    (hED : e.ExcessDemand) :
    e.basePrice < e.price := by
  unfold ExcessDemand baseCapacityNom at hED
  have hBound := e.totalNomDemand_le_price_mul_resources
  have hMul : e.basePrice * e.totalRealResources < e.price * e.totalRealResources :=
    Nat.lt_of_lt_of_le hED hBound
  exact Nat.lt_of_mul_lt_mul_right hMul


/-! ### Real Resource Ceiling & Crowding-Out Theorems -/

/-- Real government acquisition cannot exceed `realOutput + netImports`,
regardless of nominal funding regime. -/
theorem real_gov_bounded (e : Economy) :
    e.govReal ≤ e.totalRealResources := by
  unfold totalRealResources
  have h := e.real_feasible
  omega

/-- Closed-economy specialization (`netImports = 0`): real government
acquisition cannot exceed domestic `realOutput`. -/
theorem closed_real_gov_bounded (e : Economy) (hClosed : e.netImports = 0) :
    e.govReal ≤ e.realOutput := by
  have h := e.real_feasible
  omega

/-- Refutation of Poll Statement 2 within this model: no economy with
`totalRealResources = R` can achieve `govReal > R`, even under `unrestricted`
money creation. -/
theorem no_unlimited_real_spending (R : Nat) :
    ¬ ∃ e : Economy, e.regime = .unrestricted ∧ e.totalRealResources = R ∧ R < e.govReal := by
  rintro ⟨e, _, hR, hgt⟩
  have hle := e.real_gov_bounded
  omega

/-- At full utilization (`privReal + govReal = totalRealResources`) with
unchanged total real resources, strictly more real government acquisition
requires strictly less private real absorption. -/
theorem full_utilization_crowding_out (e e' : Economy)
    (hFull : e.privReal + e.govReal = e.totalRealResources)
    (hSameR : e'.totalRealResources = e.totalRealResources)
    (hMoreG : e.govReal < e'.govReal) :
    e'.privReal < e.privReal := by
  have hFeas := e'.real_feasible
  unfold totalRealResources at hFull hSameR
  omega


/-! ### Fiscal Demand Comparative Statics -/

/-- Exact scaled nominal demand identity derived from `priv_demand_eq`. -/
theorem scaled_totalNomDemand_eq (e : Economy) :
    (e.totalNomDemand : Int) * (e.mpcDen : Int) =
      (e.mpcDen : Int) * (e.privAuto : Int) +
      (e.mpcDen : Int) * (e.govNom : Int) -
      (e.mpcNum : Int) * (e.tax : Int) := by
  unfold totalNomDemand
  have hP := e.priv_demand_eq
  have hAdd :
      (((e.govNom + e.privNom : Nat) : Int)) * (e.mpcDen : Int) =
        (e.govNom : Int) * (e.mpcDen : Int) + (e.privNom : Int) * (e.mpcDen : Int) := by
    rw [Int.natCast_add, Int.add_mul]
  have hComm : (e.govNom : Int) * (e.mpcDen : Int) = (e.mpcDen : Int) * (e.govNom : Int) :=
    Int.mul_comm _ _
  omega

/-- Raising `govNom` (holding `privAuto`, `tax`, and MPC fixed) strictly raises
total nominal demand. -/
theorem higher_govNom_raises_AD (e e' : Economy)
    (hAuto : e'.privAuto = e.privAuto)
    (hTax : e'.tax = e.tax)
    (hNum : e'.mpcNum = e.mpcNum)
    (hDen : e'.mpcDen = e.mpcDen)
    (hMoreG : e.govNom < e'.govNom) :
    e.totalNomDemand < e'.totalNomDemand := by
  have h1 := e.scaled_totalNomDemand_eq
  have h2 := e'.scaled_totalNomDemand_eq
  rw [hAuto, hTax, hNum, hDen] at h2
  have hDenPos : (0 : Int) < (e.mpcDen : Int) := by exact_mod_cast e.mpcDen_pos
  have hDiff : (0 : Int) < (e'.govNom : Int) - (e.govNom : Int) := by omega
  have hProd : (0 : Int) < (e.mpcDen : Int) * ((e'.govNom : Int) - (e.govNom : Int)) :=
    Int.mul_pos hDenPos hDiff
  have hExpand :
      (e.mpcDen : Int) * ((e'.govNom : Int) - (e.govNom : Int)) =
      (e.mpcDen : Int) * (e'.govNom : Int) - (e.mpcDen : Int) * (e.govNom : Int) :=
    Int.mul_sub _ _ _
  have hScaledLt :
      (e.totalNomDemand : Int) * (e.mpcDen : Int) <
      (e'.totalNomDemand : Int) * (e.mpcDen : Int) := by omega
  have hNatLt : e.totalNomDemand * e.mpcDen < e'.totalNomDemand * e.mpcDen := by
    exact_mod_cast hScaledLt
  exact Nat.lt_of_mul_lt_mul_right hNatLt

/-- Lowering `tax` (holding `privAuto`, `govNom`, and MPC fixed, with
`0 < mpcNum`) strictly raises total nominal demand. -/
theorem lower_tax_raises_AD (e e' : Economy)
    (hAuto : e'.privAuto = e.privAuto)
    (hGov : e'.govNom = e.govNom)
    (hNum : e'.mpcNum = e.mpcNum)
    (hDen : e'.mpcDen = e.mpcDen)
    (hMpcPos : 0 < e.mpcNum)
    (hLessT : e'.tax < e.tax) :
    e.totalNomDemand < e'.totalNomDemand := by
  have h1 := e.scaled_totalNomDemand_eq
  have h2 := e'.scaled_totalNomDemand_eq
  rw [hAuto, hGov, hNum, hDen] at h2
  have hNumPos : (0 : Int) < (e.mpcNum : Int) := by exact_mod_cast hMpcPos
  have hDiff : (0 : Int) < (e.tax : Int) - (e'.tax : Int) := by omega
  have hProd : (0 : Int) < (e.mpcNum : Int) * ((e.tax : Int) - (e'.tax : Int)) :=
    Int.mul_pos hNumPos hDiff
  have hExpand :
      (e.mpcNum : Int) * ((e.tax : Int) - (e'.tax : Int)) =
      (e.mpcNum : Int) * (e.tax : Int) - (e.mpcNum : Int) * (e'.tax : Int) :=
    Int.mul_sub _ _ _
  have hScaledLt :
      (e.totalNomDemand : Int) * (e.mpcDen : Int) <
      (e'.totalNomDemand : Int) * (e.mpcDen : Int) := by omega
  have hNatLt : e.totalNomDemand * e.mpcDen < e'.totalNomDemand * e.mpcDen := by
    exact_mod_cast hScaledLt
  exact Nat.lt_of_mul_lt_mul_right hNatLt

/-- First-round balanced-budget demand effect (no income-feedback multiplier):
when `govNom = tax > 0` (`deficit = 0`) and `mpcNum < mpcDen`, total nominal
demand strictly exceeds `privAuto`. -/
theorem balanced_budget_expansion_raises_AD (e : Economy)
    (hBal : e.govNom = e.tax)
    (hPos : 0 < e.govNom)
    (hMpc : e.mpcNum < e.mpcDen) :
    e.privAuto < e.totalNomDemand := by
  have h1 := e.scaled_totalNomDemand_eq
  rw [hBal] at h1
  have hDiff : (0 : Int) < (e.mpcDen : Int) - (e.mpcNum : Int) := by omega
  have hTaxPos : (0 : Int) < (e.tax : Int) := by omega
  have hProd : (0 : Int) < ((e.mpcDen : Int) - (e.mpcNum : Int)) * (e.tax : Int) :=
    Int.mul_pos hDiff hTaxPos
  have hExpand :
      ((e.mpcDen : Int) - (e.mpcNum : Int)) * (e.tax : Int) =
      (e.mpcDen : Int) * (e.tax : Int) - (e.mpcNum : Int) * (e.tax : Int) :=
    Int.sub_mul _ _ _
  have hComm : (e.mpcDen : Int) * (e.privAuto : Int) = (e.privAuto : Int) * (e.mpcDen : Int) :=
    Int.mul_comm _ _
  have hScaledLt :
      (e.privAuto : Int) * (e.mpcDen : Int) < (e.totalNomDemand : Int) * (e.mpcDen : Int) := by
    omega
  have hNatLt : e.privAuto * e.mpcDen < e.totalNomDemand * e.mpcDen := by
    exact_mod_cast hScaledLt
  exact Nat.lt_of_mul_lt_mul_right hNatLt

end Economy


/-! ## Part 3: Concrete Coupled Witnesses & 4-Cell Independence -/

/-- Cell 1: Unrestricted issuance, positive deficit (`+100`), within capacity
(`govNom = 200`, `privNom = 720`, `totalNomDemand = 920 ≤ 1 * 1000`, `price = 1`). -/
def econUnrestrictedSlack : Economy where
  regime := .unrestricted
  cash := 0
  marketBid := 0
  govNom := 200
  tax := 100
  privAuto := 800
  privNom := 720
  mpcNum := 80
  mpcDen := 100
  mpcDen_pos := by decide
  mpc_le_one := by decide
  priv_demand_eq := by decide
  basePrice := 1
  basePrice_pos := by decide
  price := 1
  price_pos := by decide
  realOutput := 1000
  netImports := 0
  privReal := 720
  govReal := 200
  gov_nom_eq := rfl
  priv_nom_eq := rfl
  real_feasible := by decide

/-- Cell 2: Unrestricted issuance, larger deficit (`+1180`) with the *same*
`privAuto = 800`, `tax = 100`, and `privNom = 720` as Cell 1: raising `govNom`
from `200` to `1280` pushes total nominal spending (`2000 > 1 * 1000`) into
`ExcessDemand`, forcing `price = 2 > 1 = basePrice` with full-capacity clearing
(`govReal = 640`, `privReal = 360`, `privReal + govReal = 1000`). -/
def econUnrestrictedInflationary : Economy where
  regime := .unrestricted
  cash := 0
  marketBid := 0
  govNom := 1280
  tax := 100
  privAuto := 800
  privNom := 720
  mpcNum := 80
  mpcDen := 100
  mpcDen_pos := by decide
  mpc_le_one := by decide
  priv_demand_eq := by decide
  basePrice := 1
  basePrice_pos := by decide
  price := 2
  price_pos := by decide
  realOutput := 1000
  netImports := 0
  privReal := 360
  govReal := 640
  gov_nom_eq := rfl
  priv_nom_eq := rfl
  real_feasible := by decide

/-- Cell 3: Capped issuance (`limit = 50`, `cash = 0`, `tax = 100`, `marketBid = 0`,
so max funds `150 < 200 = govNom`: payment fails), yet within capacity
(`totalNomDemand = 920 ≤ 1000`, `price = 1`). -/
def econCappedSlack : Economy where
  regime := .capped 50
  cash := 0
  marketBid := 0
  govNom := 200
  tax := 100
  privAuto := 800
  privNom := 720
  mpcNum := 80
  mpcDen := 100
  mpcDen_pos := by decide
  mpc_le_one := by decide
  priv_demand_eq := by decide
  basePrice := 1
  basePrice_pos := by decide
  price := 1
  price_pos := by decide
  realOutput := 1000
  netImports := 0
  privReal := 720
  govReal := 200
  gov_nom_eq := rfl
  priv_nom_eq := rfl
  real_feasible := by decide

/-- Cell 4: Capped issuance (`limit = 50`, max funds `150 < 1280 = govNom`:
payment fails) AND excess demand (`2000 > 1000`, `price = 2 > 1`) with the
same `privAuto = 800`, `tax = 100`, and `privNom = 720` (`govReal = 640`,
`privReal = 360`, `privReal + govReal = 1000`). -/
def econCappedInflationary : Economy where
  regime := .capped 50
  cash := 0
  marketBid := 0
  govNom := 1280
  tax := 100
  privAuto := 800
  privNom := 720
  mpcNum := 80
  mpcDen := 100
  mpcDen_pos := by decide
  mpc_le_one := by decide
  priv_demand_eq := by decide
  basePrice := 1
  basePrice_pos := by decide
  price := 2
  price_pos := by decide
  realOutput := 1000
  netImports := 0
  privReal := 360
  govReal := 640
  gov_nom_eq := rfl
  priv_nom_eq := rfl
  real_feasible := by decide

/-- Supply-shock witness: same `govNom = 200`, `tax = 100`, `privAuto = 800`,
and `privNom = 720` as `econUnrestrictedSlack`, but `realOutput` drops from
`1000` to `460`, pushing total nominal spending (`920 > 1 * 460`) into
`ExcessDemand` and forcing `price = 2 > 1 = basePrice`
(`privReal + govReal = 360 + 100 = 460`). -/
def econSupplyShocked : Economy where
  regime := .unrestricted
  cash := 0
  marketBid := 0
  govNom := 200
  tax := 100
  privAuto := 800
  privNom := 720
  mpcNum := 80
  mpcDen := 100
  mpcDen_pos := by decide
  mpc_le_one := by decide
  priv_demand_eq := by decide
  basePrice := 1
  basePrice_pos := by decide
  price := 2
  price_pos := by decide
  realOutput := 460
  netImports := 0
  privReal := 360
  govReal := 100
  gov_nom_eq := rfl
  priv_nom_eq := rfl
  real_feasible := by decide

/-- Open-economy witness: `netImports = 200` lets real absorption (`1100`)
exceed domestic output (`1000`) while staying within `realOutput + netImports`
(`1200`) at `price = 1`. -/
def econOpenImports : Economy where
  regime := .unrestricted
  cash := 0
  marketBid := 0
  govNom := 300
  tax := 100
  privAuto := 880
  privNom := 800
  mpcNum := 80
  mpcDen := 100
  mpcDen_pos := by decide
  mpc_le_one := by decide
  priv_demand_eq := by decide
  basePrice := 1
  basePrice_pos := by decide
  price := 1
  price_pos := by decide
  realOutput := 1000
  netImports := 200
  privReal := 800
  govReal := 300
  gov_nom_eq := rfl
  priv_nom_eq := rfl
  real_feasible := by decide

/-- True 4-cell independence on the coupled `Economy` class:
`GovFundable` and `WithinCapacity` are independent — all four combinations
`(T,T)`, `(T,F)`, `(F,T)`, `(F,F)` are inhabited, and both `ExcessDemand`
witnesses satisfy `basePrice < price`. -/
theorem funding_and_inflation_four_cell_independence :
    (∃ e : Economy, e.GovFundable ∧ e.WithinCapacity ∧ 0 < e.deficit) ∧
    (∃ e : Economy, e.GovFundable ∧ e.ExcessDemand ∧ e.basePrice < e.price ∧ 0 < e.deficit) ∧
    (∃ e : Economy, ¬ e.GovFundable ∧ e.WithinCapacity) ∧
    (∃ e : Economy, ¬ e.GovFundable ∧ e.ExcessDemand ∧ e.basePrice < e.price) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact ⟨econUnrestrictedSlack,
      unrestricted_canFund _ _ _ _,
      by unfold Economy.WithinCapacity; decide,
      by decide⟩
  · refine ⟨econUnrestrictedInflationary,
      unrestricted_canFund _ _ _ _,
      by unfold Economy.ExcessDemand; decide, ?_, by decide⟩
    exact econUnrestrictedInflationary.excess_demand_implies_price_gt_basePrice
      (by unfold Economy.ExcessDemand; decide)
  · refine ⟨econCappedSlack, ?_, by unfold Economy.WithinCapacity; decide⟩
    exact capped_payment_fails_of_breach 50 0 100 200 (by decide)
  · refine ⟨econCappedInflationary, ?_, by unfold Economy.ExcessDemand; decide, ?_⟩
    · exact capped_payment_fails_of_breach 50 0 100 1280 (by decide)
    · exact econCappedInflationary.excess_demand_implies_price_gt_basePrice
        (by unfold Economy.ExcessDemand; decide)

/-- Supply-shock witness: unchanged `govNom`, `tax`, and `privAuto`, yet lower
`realOutput` (`460 < 1000`) moves the economy from `WithinCapacity` to
`ExcessDemand` and forces `basePrice < price`. -/
theorem supply_shock_witness :
    econUnrestrictedSlack.WithinCapacity ∧
    econSupplyShocked.govNom = econUnrestrictedSlack.govNom ∧
    econSupplyShocked.tax = econUnrestrictedSlack.tax ∧
    econSupplyShocked.privAuto = econUnrestrictedSlack.privAuto ∧
    econSupplyShocked.ExcessDemand ∧
    econSupplyShocked.basePrice < econSupplyShocked.price := by
  refine ⟨by unfold Economy.WithinCapacity; decide, rfl, rfl, rfl,
    by unfold Economy.ExcessDemand; decide, ?_⟩
  exact econSupplyShocked.excess_demand_implies_price_gt_basePrice
    (by unfold Economy.ExcessDemand; decide)

/-- Open-economy witness: `netImports > 0` lets real absorption exceed domestic
output while remaining within `realOutput + netImports` and `WithinCapacity`. -/
theorem open_economy_imports_witness :
    econOpenImports.realOutput < econOpenImports.privReal + econOpenImports.govReal ∧
    econOpenImports.privReal + econOpenImports.govReal ≤ econOpenImports.totalRealResources ∧
    econOpenImports.WithinCapacity := by
  refine ⟨by decide, by decide, by unfold Economy.WithinCapacity; decide⟩


/-! ## Axiom Audit -/

#print axioms unrestricted_canFund
#print axioms unrestricted_sequence
#print axioms capped_canFund_iff
#print axioms capped_balanced_budget_fundable
#print axioms capped_payment_fails_of_breach
#print axioms Economy.totalNomDemand_eq_price_mul_real
#print axioms Economy.totalNomDemand_le_price_mul_resources
#print axioms Economy.excess_demand_implies_price_gt_basePrice
#print axioms Economy.real_gov_bounded
#print axioms Economy.closed_real_gov_bounded
#print axioms Economy.no_unlimited_real_spending
#print axioms Economy.full_utilization_crowding_out
#print axioms Economy.scaled_totalNomDemand_eq
#print axioms Economy.higher_govNom_raises_AD
#print axioms Economy.lower_tax_raises_AD
#print axioms Economy.balanced_budget_expansion_raises_AD
#print axioms funding_and_inflation_four_cell_independence
#print axioms supply_shock_witness
#print axioms open_economy_imports_witness

end NominalCapacityVsRealLimits
