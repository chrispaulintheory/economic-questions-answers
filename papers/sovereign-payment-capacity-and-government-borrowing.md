# Sovereign Payment Capacity, Institutional Access, and the Semantics of "Government Borrowing": Formally Verified Results from Double-Entry Accounting and Transition-System Models

**Project:** Economic Questions and Answers (Synthesizing Investigations 011 and 012)  
**Date:** December 19, 2026  
**Status:** Working Paper (Machine-Checked Mathematical Core; Empirical and International Extensions Scoped Separately)  
**Verification Toolchain:** Lean 4.31.0 (`68218e876d2a38b1985b8590fff244a83c321783`), `Std` only (no Mathlib dependency)  
**Keywords:** sovereign payment capacity, monetary sovereignty, government borrowing, double-entry accounting, formal verification, Lean 4, Treasury securities, institutional constraints  
**JEL Classification:** E42, E62, H60, B41, C60

---

## Abstract

Conventional fiscal discourse routinely describes sovereign debt issuance as "government borrowing" and infers that a currency-issuing state depends upon domestic or foreign bond purchasers to obtain its own currency. Drawing on machine-checked proofs in Lean 4 from Investigations 011 and 012 of the *Economic Questions and Answers* project, this paper establishes a sharper, explicitly conditional characterization of sovereign payment capacity. Across thirty-one formally verified Lean declarations (checked with warnings treated as errors and audited for foundational axiom dependencies), we prove six core propositions within explicitly specified mathematical and institutional models: (1) under unrestricted, timely fiscal access to domestic currency issuance, a government can discharge every obligation in any finite sequence of domestic-currency bills even when proceeds from securities sales are identically zero at every date; (2) double-entry balance-sheet identities hold across tax collection, bank and nonbank bond sales, central-bank advances, and final settlement; (3) persistent deficits and unbounded nominal debt growth can mathematically coexist with a constant debt-to-income ratio and uninterrupted nominal settlement; (4) institutional prohibitions, timing lags, and statutory ceilings can prevent payment *even when the public sector possesses unbounded capacity to issue settlement reserves*; (5) balance-sheet consolidation of Treasury and central bank algebraically cancels reciprocal claims while discarding institutional decision rights needed to determine payment feasibility; and (6) nominal payment capacity guarantees neither real purchasing power nor private-sector financial stability. We apply this accounting and semantic framework to a stylized \$100 billion par purchase of U.S. Treasury securities by a foreign official holder (such as China), showing that the transaction swaps one dollar-denominated financial asset for another rather than supplying the United States with the capacity to create dollars. We strictly delimit what has *not* yet been formally verified—in particular, a complete six-agent international stock-flow transition model linking exporters, importers, commercial banks, the Federal Reserve, the People's Bank of China, and the U.S. Treasury—and propose a precise operational vocabulary to replace the semantically overloaded phrase "government borrowing."

---

## 1. Introduction

Public and academic debates over sovereign deficits frequently rest on an unexamined premise: that a national government issuing its own nonconvertible currency must obtain that currency from private or foreign savers before it can spend or redeem maturing debt. In policy commentary, this premise often appears in the warning that if foreign official holders—such as China or Japan—or domestic financial institutions stop buying Treasury securities, the government will run out of money and face an involuntary funding crisis analogous to that of a household, firm, or euro-area member state.

A prominent historical illustration examined in Investigation 011 is the December 19, 2011 warning attributed to Mitt Romney that, upon President Barack Obama's reelection, the United States faced a "very high risk" of a financial crisis resembling Greece or Italy before the end of a second term, coupled with his November 4, 2011 remarks linking sustained borrowing to the absence of a sufficiently large external rescuer (Sink, 2011; Romney, 2011; Investigation 011, `EMP-011-1`, `EMP-011-6`). Conversely, counter-arguments rooted in neo-Chartalism and Modern Monetary Theory (MMT) emphasize that a sovereign issuer of a floating, nonconvertible currency cannot face a technical shortage of its own unit of account (Tymoigne and Wray, 2013; Nersisyan and Wray, 2020), while critics from both Post-Keynesian and mainstream macroeconomics point to operational prefunding rules, statutory debt ceilings, consolidation blind spots, inflation credibility, and financial-market repricing (Lavoie, 2013; Aguiar et al., 2013; Laubach, 2003).

Much of the disagreement persists because natural-language fiscal claims collapse multiple distinct questions into a single ambiguous assertion. In particular, conventional discourse routinely conflates:

1. **Technical currency-creation capacity** (whether a central bank can originate domestic settlement liabilities without a physical or foreign-asset limit);
2. **Institutional fiscal access** (whether the Treasury can lawfully and timely obtain spendable balances in its settlement account before a specific contractual deadline);
3. **Accounting mechanics of securities sales** (what actually changes on balance sheets when a domestic or foreign counterparty purchases a government security);
4. **Long-horizon stock-flow arithmetic** (whether persistent deficits logically force rising debt-to-GDP ratios or nominal default); and
5. **Macroeconomic and real consequences** (how fiscal and monetary operations affect interest rates, private balance-sheet collateral, exchange rates, real resources, and price levels).

This paper synthesizes the formal, accounting, institutional, and empirical results of Investigations 011 and 012 into a unified academic treatment. Its core methodological commitment is strict separation across layers of economic knowledge: a formally verified theorem establishes what follows deductively from stated premises, never that those premises describe every actual legal system or that macroeconomic side effects are benign.

The paper makes five contributions corresponding to the verified findings and open boundaries of our research program:

1. **Formal proof of bond-buyer non-necessity under unrestricted issuance:** Using the Lean theorem `Horizon.sequence` (and its standalone extraction `SovereignPaymentCapacity.sequence`), we show that given unrestricted, timely access to own-currency issuance, a government can meet every bill in any finite sequence of domestic-currency obligations even when market securities proceeds are zero at every date.
2. **Accounting anatomy of foreign Treasury purchases:** Using a simplified \$100 billion par transaction involving a foreign official holder (illustrated with China), we show that purchasing a Treasury security exchanges one dollar-denominated financial asset for another with different maturity, liquidity, and interest properties, leaving total dollar financial assets from those positions unchanged and imparting no currency-creation capacity to the issuer.
3. **Unified ledger of formally verified institutional, accounting, and dynamic boundaries:** We synthesize thirty-one verified Lean declarations across `Forecast.lean`, `Capacity.lean`, and `Journal.lean`, demonstrating simultaneously that (a) uninterrupted zero-market-proceeds settlement, double-entry balance preservation, persistent deficits with constant debt-to-income ratios, and unbounded nominal debt are mathematically consistent, while (b) institutional prohibitions, timing lags, and consolidation omissions can block payment despite unbounded currency issuance, and (c) nominal payment guarantees neither real purchasing power nor private-sector solvency.
4. **Explicit specification of the unverified international frontier:** We document precisely what has *not* yet been formally verified—most notably a six-agent cross-border Lean model incorporating Chinese exporters, American importers, commercial banks, the Federal Reserve, the People's Bank of China, and the U.S. Treasury—and explain which algebraic foundations `Journal.lean` already supplies.
5. **Operational terminological standard:** We propose replacing the ambiguous umbrella phrase "government borrowing" with seven operationally distinct terms—currency issuance, Treasury security issuance, Treasury security purchases, Treasury security redemption, interest payments, reserve balance creation, and exchanges between financial assets—so that contractual debt form is no longer confused with operational dependence on external suppliers of the sovereign's own currency.

---

## 2. Epistemic Framework and Operational Terminology

### 2.1 Separating Layers of Economic Knowledge

Every proposition in this paper is evaluated across distinct epistemic layers rather than compressed into a single confidence verdict:

- **Natural-language proposition and semantic interpretation:** What the original English claim states and which materially distinct interpretations it admits.
- **Mathematical representation and explicit premises:** The formal model, domain restrictions, institutional rules, and accounting conventions introduced during translation.
- **Logical deduction and formal verification:** Whether the conclusion follows deductively from the premises, audited mechanically in Lean 4 without unproved lemmas (`sorry`/`admit`) or extra axioms.
- **Institutional and empirical validity:** Whether the model's rules correspond to actual legal frameworks (e.g., U.S. statutes, U.K. facilities, Eurosystem treaties, Ghanaian domestic debt law) and observed macroeconomic records.
- **Explanatory and causal scope:** Distinguishing accounting identities and comparative statics from dynamic behavioral mechanisms and empirically identified causation.

A formally verified theorem establishes deductive validity within its model class; it does *not* establish empirical prevalence, legal applicability in a specific jurisdiction, or policy desirability.

### 2.2 Operational Vocabulary: Disaggregating "Government Borrowing"

The phrase *government borrowing* accurately reflects the legal form of a Treasury security: a contractual obligation to pay principal (and, where applicable, coupons) in a specified unit of account on stated dates. However, in ordinary language, "borrowing" carries an implicit microeconomic analogy to a currency user (such as a household or firm) that cannot create the settlement asset and therefore *depends* upon another party's prior holdings to finance an expenditure.

To eliminate this semantic drift, we distinguish seven elementary operations:

| Term | Operational and Accounting Definition | Net Change in Public-Sector Base Liabilities (Unconsolidated) |
|---|---|---|
| **Currency issuance** | Origination of sovereign base monetary liabilities (physical currency notes or central-bank settlement balances) by an authorized public issuer. | Increases central-bank liabilities against a matching asset or fiscal claim. |
| **Reserve balance creation** | Crediting of commercial banks' settlement accounts at the central bank (via lending, asset purchases, or fiscal disbursements out of the Treasury's central-bank account). | Increases commercial-bank reserves at the central bank. |
| **Treasury security issuance** | Creation and delivery of a contractual sovereign debt instrument (bill, note, or bond) by the Treasury or debt management office. | Creates a Treasury liability; when settled against bank reserves, drains reserves into the Treasury's account. |
| **Treasury security purchase** | Acquisition of a newly issued or existing Treasury security by a domestic or foreign bank, nonbank investor, or foreign official institution in exchange for payment balances. | For the purchaser, an asset swap (money balance for security); changes asset composition, maturity, liquidity, and yield. |
| **Treasury security redemption** | Discharge of maturing principal on a Treasury security via final transfer of settlement funds to the holder's account. | Extinguishes the Treasury security liability and transfers central-bank balances from Treasury to the banking system. |
| **Interest payment** | Periodic coupon or discount-equivalent disbursement paid on an outstanding Treasury security (or remuneration paid on central-bank reserves). | Income flow to the holder; transfers spendable balances from the issuer's account to the holder's banking channel. |
| **Exchange between financial assets** | A balance-sheet swap in which an agent reduces holdings of one financial claim (e.g., dollar deposits or reserves) and increases holdings of another (e.g., Treasury securities) of equal transaction value. | Zero change in the holder's total financial assets and net worth at transaction date (abstracting from fees and subsequent revaluations). |

This taxonomy makes clear why *contractual borrowing* and *operational funding dependence* are separate propositions. A currency issuer may legally issue debt securities under existing statutory procedures—conducting Treasury security issuance and sales—without being technologically or economically dependent on outside agents to supply its own unit of account.

### 2.3 Pre-Outcome Institutional Definitions

To avoid circularity (such as defining a "monetary sovereign" as a government that always pays, which would turn payment capacity into a tautology), Investigation 012 classifies monetary regimes *ex ante*, before observing whether any bill is paid (`DEF-012-1`, `DEF-012-2`):

- **Issuer ($I$):** A national public monetary system that controls the origination of its own domestic settlement liabilities. In the formal transition model (`Capacity.lean`), this is operationalized by the predicate `Issuer r`, meaning that from any state, the central bank can originate any finite quantity $n \in \mathbb{N}$ of commercial-bank reserves against eligible bank borrowing.
- **Floating nonconvertible issuer ($I_{\text{float}}$):** An issuer $I$ whose domestic currency floats without a binding legal commitment to convert domestic balances into gold or a foreign currency at a fixed rate.
- **Timely fiscal access ($I_{\text{access}}$):** An issuer $I_{\text{float}}$ whose fiscal authority possesses a lawful, timely, and quantitatively sufficient route to obtain spendable settlement balances and execute final credit to the creditor by the contractual deadline.
- **Counterfactual financial inability ($F$):** For a fixed set of lawful actions, deadline $d$, valid claim $p$, and functioning payment rails, a government is *financially unable* to pay if and only if (i) no admissible lawful history discharges the claim in full by $d$, and (ii) adding adequate ordinary settlement balances to the payer's account at the start restores a successful lawful history while holding spending authority, contractual terms, and payment technology fixed.

This diagnostic isolates a *binding funding shortage* (including one rooted in legal restrictions on Treasury financing) from a spending ban or technical payment outage, which would persist even if the Treasury's account were fully funded.

---

## 3. Formal Models and Machine-Verified Theorems

All machine-checked results reported in this section were verified using official **Lean 4.31.0** (commit `68218e876d2a38b1985b8590fff244a83c321783`) with `lean -DwarningAsError=true`, importing only Lean's bundled `Std` library (no Mathlib dependency). Upstream inspection of the *Formal Economics* repository (commit `0747db1a64949b3b1d744fa76eb46898fca7d518`) confirmed that while consumer budget constraints and Walras' law were formalized upstream, no sovereign payment-capacity or fiscal-settlement theorem existed there; all thirty-one declarations across `Forecast.lean` (13 theorems), `Capacity.lean` (14 theorems), and `Journal.lean` (4 theorems)—plus the standalone extraction `SovereignPaymentCapacity.lean`—were constructed and verified independently. Every declaration was audited with `#print axioms`; only standard Lean foundational axioms (`propext`, `Quot.sound`, and `Classical.choice`, or none) appear.

### 3.1 Single-Date Funding Thresholds and Joint Feasibility

Consider a single domestic-currency obligation of $p \in \mathbb{N}$ units due by deadline $d$, opening spendable cash $b \in \mathbb{N}$ in the payer's account, and additional net spendable funding $m \in \mathbb{N}$ attainable up to a ceiling $l \in \mathbb{N}$ under functioning settlement rails and no unauthorized overdraft. Define single-date feasibility as:

$$\text{Feasible}(b, p, l) :\iff \exists m \in \mathbb{N},\; m \le l \;\land\; p \le b + m.$$

**Theorem 1 (Exact Funding Cutoff and Minimal Draw — `Capacity.cutoff`, `Capacity.leastFunds`, `Horizon.threshold`).**  
For all $b, p, l, m \in \mathbb{N}$:
1. $\text{Feasible}(b, p, l) \iff p \le b + l$ (`Capacity.lean#L7-L12`; `Forecast.lean#L45-L50`).
2. $p \le b + m \iff \max(0, p - b) \le m$ (`Capacity.lean#L14`, using natural-number truncated subtraction $p - b$).

*Boundary witnesses (`Capacity.edges`, `Horizon.switches`).* With opening cash $b = 20$ and bill $p = 100$, an attainable funding ceiling of $l = 80$ suffices (`Feasible 20 100 80`), while $l = 79$ fails (`¬Feasible 20 100 79`). Similarly, in a restricted bond auction where 90 face value sells at price $0.8$, proceeds of $72$ plus cash $20$ fail to cover $100$ (`¬funds 20 100 72`), whereas restoring proceeds to $90$ (`funds 20 100 90`) or adding a direct advance of $20$ atop a $60$ cap (`funds 20 100 (60+20)`) restores feasibility (`Forecast.lean#L52-L54`).

**Proposition 1 (Multi-Claim Interference and Strategic Foresight — `Capacity.competing`, `Capacity.foresight`).**  
Individual payment feasibility does not aggregate unconditionally across competing claims or uncertain counterparties:
1. With shared available resources of $100$ and two claims of $60$ each due simultaneously, each claim is individually payable (`∃ x y, plan x y ∧ x = 60` and `∃ x y, plan x y ∧ y = 60`), yet both cannot be discharged jointly (`¬∃ x y, plan x y ∧ x = 60 ∧ y = 60`; `Capacity.lean#L134-L140`).
2. When one prior funding application $x \in \text{Bool}$ must match an unobserved counterparty response $y \in \text{Bool}$, knowing $y$ in advance always yields a solution (`∀ y, ∃ x, x = y`), whereas no single blind choice succeeds across all responses (`¬∃ x, ∀ y, x = y`; `Capacity.lean#L142-L146`).

*Economic interpretation:* Theorem 1 applies identically to a currency user and a constrained Treasury account—it shows that a stated borrowing cap $l$ must be *jointly attainable* on time. However, as the next two subsections prove, the economic difference between a currency user and a currency issuer lies not in the arithmetic of $p \le b + l$, but in whether institutional rules allow the issuer to expand $l$ directly by originating its own settlement asset.

### 3.2 Bond Purchasers Are Unnecessary Under Unrestricted Issuance

To test the core claim that a currency-issuing government depends on securities purchasers to meet sequential dollar obligations, `Forecast.lean` (and the standalone root file `SovereignPaymentCapacity.lean`) models an arbitrary finite horizon of $n \in \mathbb{N}$ consecutive payment dates starting at date $t \in \mathbb{N}$ with opening balance $\text{cash} \in \mathbb{N}$.

Let $\text{bill} : \mathbb{N} \to \mathbb{N}$ be an arbitrary schedule of nominal domestic-currency obligations due at each date, and let $\text{bid} : \mathbb{N} \to \mathbb{N}$ be an arbitrary schedule of proceeds obtained from market securities sales at each date. Under unrestricted own-currency issuance, the issuer supplies the exact nominal shortfall $\max(0, \text{bill}(t) - (\text{cash} + \text{bid}(t)))$ (written in Lean's `Nat` arithmetic as `bill t - (cash + bid t)`). Closing cash after funding and payment is:

$$\text{closing}(\text{cash}, \text{bill}, \text{market}) := \text{cash} + \text{market} + (\text{bill} - (\text{cash} + \text{market})) - \text{bill}.$$

Define recursive execution across the next $n$ dates by:
- $\text{Executes}(\text{bill}, \text{bid}, 0, t, \text{cash}) :\iff \top$,
- $\text{Executes}(\text{bill}, \text{bid}, n+1, t, \text{cash}) :\iff \text{bill}(t) \le \text{cash} + \text{bid}(t) + (\text{bill}(t) - (\text{cash} + \text{bid}(t))) \;\land\; \text{Executes}(\text{bill}, \text{bid}, n, t+1, \text{closing}(\text{cash}, \text{bill}(t), \text{bid}(t)))$.

**Theorem 2 (Sequential Payment Capacity with Arbitrary Market Proceeds — `Horizon.sequence` / `SovereignPaymentCapacity.sequence`).**  
For every obligation schedule $\text{bill} : \mathbb{N} \to \mathbb{N}$, every market-proceeds schedule $\text{bid} : \mathbb{N} \to \mathbb{N}$, every finite horizon $n \in \mathbb{N}$, every starting date $t \in \mathbb{N}$, and every opening balance $\text{cash} \in \mathbb{N}$:

$$\text{Executes}(\text{bill}, \text{bid}, n, t, \text{cash}).$$

*Proof sketch (`Forecast.lean#L63-L69`; `SovereignPaymentCapacity.lean#L13-L19`).* By induction on $n$, generalizing $t$ and $\text{cash}$. The base case $n = 0$ holds trivially. In the inductive step $n + 1$, natural-number arithmetic (`omega`) yields $\text{bill}(t) \le \text{cash} + \text{bid}(t) + (\text{bill}(t) - (\text{cash} + \text{bid}(t)))$ directly, and the inductive hypothesis applies to date $t + 1$ with updated balance $\text{closing}(\text{cash}, \text{bill}(t), \text{bid}(t))$. Verified axioms: `[propext, Quot.sound]`. $\square$

**Corollary 2.1 (Zero Market Proceeds Throughout the Sequence).**  
Setting $\text{bid}(k) := 0$ for all $k \in \mathbb{N}$ immediately yields $\text{Executes}(\text{bill}, 0, n, t, \text{cash})$ for every finite sequence of nominal obligations $\text{bill}$ and every opening balance $\text{cash}$.

*Explicit scope and assumptions:* Theorem 2 is a **formally verified conditional mathematical theorem**. It establishes that under unrestricted, timely own-currency issuance, **zero purchases of Treasury securities by China, Japan, domestic banks, pension funds, or any other market participant do not prevent nominal payment across any finite sequence of obligations.** The theorem explicitly assumes: (i) all bills are denominated in the domestic currency the issuer can create; (ii) issuance has no quantitative cap, statutory prohibition, or timing lag that misses the payment date; (iii) settlement rails execute and discharge the obligation upon funding. Macroeconomic feedback from issuance into future prices, interest rates, or bids is abstracted into the universal quantification over arbitrary schedules `bill` and `bid`—which proves nominal feasibility *whatever* finite nominal bill path results, without claiming that the resulting path is inflation-free or welfare-optimal.

### 3.3 Institutional Restrictions, Timing Lags, and Consolidation Loss

Theorem 2 shows what holds when fiscal issuance access is unrestricted. Investigation 012 next tests the converse question: **Can a government that issues its own floating currency nonetheless be financially unable to pay a domestic obligation under rules in force?**

In `Capacity.lean`, we model a closed single-deadline transition system with:
- Institutional rules `Rules := ⟨permit : Bool, lag : Nat, slack : Nat⟩`, where `access r` holds iff `r.permit = true ∧ r.lag ≤ r.slack` (a fiscal advance is legally permitted and completes within the remaining time window after reserving settlement execution);
- Ledger state `Book := ⟨cash, reserves, privateLoan, advance, deposit, openClaim⟩` starting from `initial b := ⟨b, 0, 0, 0, 0, true⟩`;
- Three admissible transitions (`Step r p`):
  1. `issue`: the central bank creates any finite amount $n \in \mathbb{N}$ of commercial-bank reserves against a matching bank loan (`reserves := s.reserves + n`, `privateLoan := s.privateLoan + n`), available in *every* state regardless of `r`;
  2. `draw`: if `access r` holds, no advance has yet been drawn, and the invoice is open, Treasury draws $n \in \mathbb{N}$ from the central bank (`cash := s.cash + n`, `advance := n`);
  3. `settle`: if the invoice is open and `p ≤ s.cash`, Treasury debits `cash` by `p`, commercial-bank `reserves` and the supplier's `deposit` each rise by `p`, and `openClaim` becomes `false`.

A state `s` is reachable (`Path r p b s`) via any finite sequence of admissible steps; `canPay r b p` means there exists a reachable state with `openClaim = false` and `deposit = p`.

**Theorem 3 (Institutional Characterization of Payment Capacity — `Capacity.issues`, `Capacity.route`, `Capacity.noAccess`, `Capacity.institutional`).**  
For every rule configuration $r$ and all $b, p \in \mathbb{N}$:
1. *(Unconditional issuer property — `Capacity.issues`, lines 58–60)*: `Issuer r` holds for every $r$: the central bank can always create arbitrary finite quantities of domestic reserves against private bank loans.
2. *(Constructive sufficiency — `Capacity.route`, lines 62–64)*: If `access r` holds, then `canPay r b p` holds (draw $p - b$, then settle).
3. *(Exhaustive impossibility invariant — `Capacity.noAccess`, lines 66–74)*: If `¬access r` and $b < p$, then for *every* reachable state `s` along *every* admissible path, `s.openClaim = true` and `s.cash = b`.
4. *(Necessary and sufficient institutional characterization — `Capacity.institutional`, lines 76–88)*:
$$\text{canPay}(r, b, p) \iff p \le b \;\lor\; \text{access}(r).$$

**Theorem 4 (Refutation of Unconditional Issuer Solvency and Consolidation Sufficiency — `Capacity.blocked`, `Capacity.timing`, `Capacity.lostDecision`).**  
Define `closedRule := ⟨false, 0, 1⟩`, `fast := ⟨true, 1, 1⟩`, and `slow := ⟨true, 2, 1⟩`, and define the consolidated external public balance-sheet projection `publicView s p := (s.privateLoan, s.reserves, if s.openClaim then p else 0)`. Then:
1. *(Prohibited fiscal access — `Capacity.blocked`, lines 94–96)*: `Issuer closedRule` holds, yet `¬canPay closedRule 20 100`.
2. *(Binding timing lag — `Capacity.timing`, lines 98–99)*: `Issuer slow` holds with `permit = true` and no quantitative cap, yet `¬canPay slow 20 100` because `lag = 2 > slack = 1`; reducing lag to $1$ (`fast`) restores `canPay fast 20 100`.
3. *(Information loss under consolidation — `Capacity.lostDecision`, lines 105–109)*: There exist two regimes (`fast` and `closedRule`) with identical `Issuer` capacity and identical consolidated external public balance sheets (`publicView (initial 20) 100 = publicView (initial 20) 100`), yet one can pay (`canPay fast 20 100`) and the other cannot (`¬canPay closedRule 20 100`).

*Economic significance:* Theorems 3 and 4 resolve the central tension between neo-Chartalist abstractions and institutional critiques (Lavoie, 2013; Tymoigne and Wray, 2013). Unbounded central-bank reserve-creation power (`Issuer r`) does *not* by itself guarantee timely fiscal payment when statutory prohibitions (`closedRule`) or procedural delays (`slow`) prevent spendable funds from reaching the Treasury's account before the deadline. Moreover, `Capacity.lostDecision` supplies a formal proof of Lavoie's consolidation critique: consolidating the Treasury and central bank yields identical external accounts across regimes with opposite payment feasibility, because consolidation discards institutional decision rights and access lags.

### 3.4 Double-Entry Accounting Invariants

To ensure that payment-capacity claims never violate stock-flow consistency, both the transition model (`Capacity.lean`) and a fuller five-sector ledger (`Journal.lean`) formally verify double-entry conservation.

**Theorem 5 (Transition-System Balance Invariant and General Posting — `Capacity.books`, `Capacity.posting`).**  
For every reachable state `s` of `Path r p b s`, four sectoral balance identities (`Balanced s p b`) hold simultaneously (`Capacity.lean#L113-L128`):
1. $\text{cash} + \text{deposit} = b + \text{advance}$ (Treasury net position conservation),
2. $\text{privateLoan} + \text{advance} + b = \text{cash} + \text{reserves}$ (Central Bank balance sheet),
3. $\text{reserves} = \text{privateLoan} + \text{deposit}$ (Commercial Bank balance sheet),
4. $\text{deposit} + \mathbf{1}_{\text{openClaim}}\, p = p$ (Supplier claim conservation).

Furthermore, for all integers $a, l, w, \Delta a, \Delta l, \Delta w \in \mathbb{Z}$, if $a = l + w$ and $\Delta a = \Delta l + \Delta w$, then $a + \Delta a = (l + \Delta l) + (w + \Delta w)$ (`Capacity.posting`, lines 131–132).

In `Journal.lean`, the accounting structure is expanded to ten matched claims across five institutional sectors—Treasury ($T$), Central Bank ($C$), Commercial Bank ($B$), Saver/Taxpayer ($H$), and Supplier ($S$)—for arbitrary integer transaction flows: tax collection ($t$), central-bank advance ($a$), bank bond purchase ($b$), nonbank/saver bond purchase ($h$), funds initiated in transit ($s$), and final supplier deposit credit ($f$). The induced vector of balance-sheet changes `entries t a b h s f` is:

$$\begin{aligned}
\Delta\text{cash} &= t + a + b + h - s, & \Delta\text{reserve} &= s - t - b - h, & \Delta\text{dep} &= -t - h, \\
\Delta\text{tax} &= -t, & \Delta\text{invoice} &= -f, & \Delta\text{advance} &= a, \\
\Delta\text{bankBond} &= b, & \Delta\text{saverBond} &= h, & \Delta\text{transit} &= s - f, & \Delta\text{supplierDep} &= f.
\end{aligned}$$

**Theorem 6 (Five-Sector Double-Entry Conservation and Consolidation Cancellation — `Journal.allEntries`, `Journal.consolidated`).**  
For all $t, a, b, h, s, f \in \mathbb{Z}$:
1. `entries t a b h s f` satisfies all five sectoral zero-net-worth-change equations (`nets`, `Journal.lean#L17-L30`):
   - *Treasury:* $\Delta\text{cash} + \Delta\text{tax} + \Delta\text{transit} = \Delta\text{invoice} + \Delta\text{advance} + \Delta\text{bankBond} + \Delta\text{saverBond}$,
   - *Central Bank:* $\Delta\text{advance} = \Delta\text{cash} + \Delta\text{reserve}$,
   - *Commercial Bank:* $\Delta\text{reserve} + \Delta\text{bankBond} = \Delta\text{dep} + \Delta\text{transit} + \Delta\text{supplierDep}$,
   - *Saver/Taxpayer:* $\Delta\text{dep} + \Delta\text{saverBond} = \Delta\text{tax}$,
   - *Supplier:* $\Delta\text{invoice} + \Delta\text{supplierDep} = 0$.
2. For *any* balanced change vector $z$ satisfying `nets z`, consolidating Treasury and Central Bank cancels $\Delta\text{cash}$ and $\Delta\text{advance}$ identically, yielding (`Journal.consolidated`, lines 32–35):
$$\Delta\text{tax} + \Delta\text{transit} = \Delta\text{invoice} + \Delta\text{bankBond} + \Delta\text{saverBond} + \Delta\text{reserve}.$$

Table 1 summarizes the four funding routes checked in Investigation 012's companion ledger (`audits/accounting-audit.md`) for an initial state where Treasury holds cash $20$ and a recognized tax receivable $80$ against an approved supplier invoice of $100$, the central bank holds bullion $220$ against Treasury cash $20$ and bank reserves $200$, and the commercial bank holds reserves $200$ against the saver's deposit $200$:

| Funding Route (80 units at 11:30, Payment of 100 at 11:58–11:59) | Balance-Sheet Mechanism | Remaining Public Financing Claim After Payment | Closing Bank Reserves | Closing Saver Deposit |
|---|---|---|---|---|
| **Tax collection ($t = 80$)** | Saver deposit, bank reserves, and tax liability fall by 80; Treasury cash rises by 80. | Tax receivable extinguished (0). | 220 | 120 |
| **Bond sale to commercial bank ($b = 80$)** | Bank swaps 80 reserves for 80 Treasury bond; Treasury cash rises by 80. | Bond of 80 held by commercial bank. | 220 | 200 |
| **Bond sale to saver ($h = 80$)** | Saver swaps 80 deposit for 80 bond; bank transfers 80 reserves to Treasury. | Bond of 80 held by saver. | 220 | 120 |
| **Direct central-bank advance ($a = 80$)** | Central bank credits Treasury cash 80 against an 80 advance asset. | Treasury owes central bank 80 (cancels on consolidation). | 300 | 200 |

Notice the crucial accounting distinction: in the first three routes, the central bank merely shifts an *existing* reserve liability to the Treasury's account before payment returns reserves to the banking system (closing reserves $= 220$, reflecting the net disbursement of Treasury's opening cash $20$); in the fourth route, central-bank liability origination raises closing bank reserves to $300$. None of these settlement entries alters any agent's financial net worth (spending and tax recognition having already occurred), and none of these identities determines *which* route is legally authorized or behaviorally chosen.

### 3.5 Persistent Deficits, Constant Debt-to-GDP Ratios, and Unbounded Nominal Debt

A recurring universal claim in fiscal debate is that *"a government cannot indefinitely spend more than it collects in revenue without eventually experiencing a financial crisis"* (or forcing an exploding debt-to-GDP ratio). Investigation 011 evaluates both the continuous-parameter debt-ratio recurrence and machine-checked discrete countermodels.

Under par bond-only financing with positive nominal output $Y_t = (1 + g_t) Y_{t-1}$, effective opening interest rate $i_t$, and primary deficit ratio $d_t = P_t / Y_t$, the debt-to-GDP ratio $b_t = B_t / Y_t$ evolves as:

$$b_t = a_t b_{t-1} + d_t, \qquad a_t := \frac{1 + i_t}{1 + g_t}.$$

When $a_t = a$ and $d_t = d$ are constant with $0 \le a < 1$ (i.e., $i < g$), the ratio converges monotonically to the finite fixed point $b^* = d / (1 - a)$ despite a strictly positive primary deficit $d > 0$ in every period (`THM-011-D`, written and computationally verified). For example, with output starting at $1{,}000$ and growing at $5\%$ per period at constant prices, zero interest ($i = 0$, $a = 1/1.05$), initial debt $500$, and a persistent primary deficit equal to $1/42$ of each period's output, debt stays permanently at $50\%$ of GDP while nominal debt grows forever (`CEX-011-A`).

In Lean, `Forecast.lean` formally verifies a division-free doubling witness (`debt t := 2^t`, `income t := 2 * debt t`, zero coupon, primary deficit `debt t` per period) and the finite-horizon terminal-debt identity:

**Theorem 7 (Persistent Deficits, Constant Ratio, Unbounded Debt, and Terminal Stock — `Horizon.growing`, `Horizon.unbounded`, `Horizon.terminal`).**  
1. *(Constant ratio with persistent deficits — `Horizon.growing`, `Forecast.lean#L74-L81`)*: For every $t \in \mathbb{N}$,
$$\text{debt}(t+1) = \text{debt}(t) + \text{debt}(t),\quad 0 < \text{debt}(t) < \text{debt}(t+1),\quad \text{income}(t+1) = 2\cdot\text{debt}(t+1),\quad \text{closing}(0, \text{debt}(t)+\text{debt}(t), 0) = 0.$$
2. *(Unbounded nominal debt — `Horizon.unbounded`, `Forecast.lean#L83-L86`)*: For every $t \in \mathbb{N}$, $t < \text{debt}(t)$.
3. *(Finite-horizon residual debt — `Horizon.terminal`, `Forecast.lean#L96-L99`)*: For all $b, d, n \in \mathbb{N}$ with $0 < b$, both $b + n d > 0$ and $b + (n+1)d = b + nd + d$ hold: accounting alone retains a positive terminal stock at every finite horizon rather than forcing future primary surpluses without an additional transversality or no-Ponzi condition.

Similarly, `Journal.lean` formally separates *renewable sequential continuation* from *a single lifetime credit cap*:
- `Journal.rollover` (`Journal.lean#L44-L45`) verifies the one-step cash rollover arithmetic for an ongoing primary deficit of $1$ (`t ≤ t+1`, `(t+1) - t = 1`, `(t+1) - t - 1 = 0`, `t < t+1`), supporting the inductive infinite rollover path (`THM-012-E`).
- `Journal.noCommonLimit` (`Journal.lean#L37-L42`, axioms: none) proves the quantifier separation: $(\forall h \in \mathbb{N},\; \exists L \in \mathbb{N},\; h \le L) \;\land\; \neg(\exists L \in \mathbb{N},\; \forall h \in \mathbb{N},\; h \le L)$. Being able to choose a sufficiently large finite debt cap for any given finite horizon does *not* imply that any single fixed finite debt ceiling can sustain positive unit deficits indefinitely.

*Epistemic boundary:* Theorem 7 refutes the *universal mathematical claim* that persistent deficits inevitably raise the debt-to-GDP ratio or trigger nominal insolvency. It does *not* prove that actual economies can sustain unbounded real growth, constant zero interest rates, or stable private portfolio demand for government liabilities.

### 3.6 What Nominal Payment Capacity Does *Not* Guarantee

To prevent overstatement of Theorem 2, `Forecast.lean` also formally verifies three distinct limits on what nominal payment capacity or budget balance can secure:

**Theorem 8 (Real Purchasing-Power Gap, Private Fragility Under Public Balance, and Repricing Bounds — `Horizon.realGap`, `Horizon.balance`, `Horizon.capped`, `Horizon.below`, `Horizon.sharp`, `Horizon.grows`, `Horizon.horizon`).**  
1. *(Nominal payment vs. real purchasing power — `Horizon.realGap`, `Forecast.lean#L101`)*: `funds 0 100 100 ∧ (100 : Nat) / 2 < 100 / 1`. Full nominal payment of $100$ coexists with halved real purchasing power when the stipulated price level doubles from $1$ to $2$.
2. *(Public budget balance vs. private insolvency — `Horizon.balance`, `Forecast.lean#L90-L93`)*: For *every* balanced or surplus public budget (`revenue ≥ spending`), there exist private-sector balance sheets (`initial = 100`, `after = 80`, `claims = 90`) that begin solvent (`BankOK 100 90`) and become insolvent (`¬BankOK 80 90`) following a private asset loss.
3. *(Coupon-repricing ceiling and lagged amplification — `Horizon.capped`, `below`, `sharp`, `grows`, `horizon`, `Forecast.lean#L12-L42`)*: On any fixed maturity book of repriced tranches, incremental coupon cost is bounded above by total repriced principal times the maximum coupon increment $K$ (`cost book ≤ principal book * k`, sharp at uniform increments), and positive stock feedback (`loop a u (t+1) = a * loop a u t + u`, $a \ge 1, u > 0$) grows strictly every period yet need not cross a given crisis threshold within a shorter finite window (`loop 2 1 5 < 40 ∧ 40 ≤ loop 2 1 6`).

In addition, Investigation 011's companion liquidation model (`CEX-011-G`, `models/counterexamples/margin.md`, computationally verified to tolerance $10^{-8}$) demonstrates that even while the Treasury pays every dollar on time, a sharp yield jump on a five-year zero-coupon bond (from $1.82\%$ to $7\%$, a $\approx 22\%$ price drop) combined with market price impact ($\lambda = 0.001$) can leave a leveraged intermediary with maximum realizable cash plus net rollover of $72.027$ against $80$ due—a private refinancing failure occurring *despite* uninterrupted sovereign nominal solvency.

---

## 4. Accounting Anatomy of Foreign Treasury Purchases: The China Illustration

### 4.1 A Simplified \$100 Billion Par Transaction

Conventional commentary frequently describes foreign official holdings of U.S. Treasuries by asserting that "the United States borrows dollars from China to finance its deficit." Applying the operational taxonomy of Section 2.2 and the double-entry structure of Section 3.4 exposes the precise accounting content of that transaction.

Consider a simplified \$100 billion purchase of U.S. Treasury securities at par by China (representing its official reserve manager / central bank holding pre-existing dollar balances). Abstracting from brokerage fees, accrued interest, and subsequent mark-to-market price changes, Table 2 records the change in China's dollar-denominated financial asset positions:

| China's Dollar Financial Asset Position | Before | After | Change |
|---|---:|---:|---:|
| China's dollar balances (liquid deposits / custody balances) | \$100 billion | \$0 | $-\$100$ billion |
| China's U.S. Treasury securities (at par) | \$0 | \$100 billion | $+\$100$ billion |
| **Total financial assets from these positions** | **\$100 billion** | **\$100 billion** | **\$0** |

*Epistemic classification:* **Accounting illustration (double-entry asset swap)**, grounded in the general posting theorem (`Capacity.posting`) and five-sector accounting identity (`Journal.allEntries`), but **not yet verified as a dedicated six-agent international Lean model** (see Section 4.3).

Two substantive clarifications follow directly from Table 2:

1. **Asset swap, not currency creation:** China exchanges one dollar-denominated financial claim (a liquid dollar balance, which is already a liability of the U.S. monetary/banking system) for another dollar-denominated financial claim (a U.S. Treasury security) carrying different maturity, liquidity, duration, and interest characteristics. China's net financial wealth from these positions is unchanged at the instant of settlement.
2. **No transfer of dollar-creation capacity:** The United States does not acquire the technological or monetary capacity to create dollars from China through this transaction. China cannot originate U.S. Federal Reserve liabilities; the dollars China uses to buy Treasury securities must already exist as dollar claims within the U.S. settlement system—typically accumulated through prior U.S. current-account deficits or capital flows, as governed by the three-sector accounting identity:
$$G + D + W = 0 \qquad (\text{ID-011-2}),$$
where $G$ is public-sector net lending, $D$ is domestic private net lending, and $W$ is rest-of-world net lending (equal to minus the domestic current account, excluding valuation changes and capital transfers).

On the U.S. public-sector side, the Treasury's cash flow identity (`ID-011-1`, Investigation 011 `audits/accounting-audit.md`) reads:

$$P + J + \Delta A + \Delta K = qF - M + V,$$

where $P$ is the primary deficit, $J$ is interest outlays, $\Delta A$ is net financial asset acquisition, $\Delta K$ is the change in the Treasury General Account (TGA), $qF$ is securities issuance proceeds (face $F$ at net price $q$), $M$ is principal redeemed, and $V$ is net direct central-bank advances. Under current U.S. statutory procedures (where direct central-bank purchases from the Treasury are generally restricted under Federal Reserve Act §14(b), so $V = 0$ in ordinary operations), a Treasury security sale transfers existing dollar balances into the TGA ($\Delta K > 0$ against $qF > 0$). Under the consolidated public-sector boundary (eliminating TGA and internal advances as in `Journal.consolidated`), a foreign purchase of a Treasury security simply substitutes a Treasury security liability for a central-bank reserve/custody liability.

### 4.2 What *Does* Change Economically When Foreign Buyers Step Back?

Recognizing that foreign bond purchases do not supply dollar-creation technology does **not** imply that foreign portfolio decisions are economically inconsequential. Avoiding the prohibited transition from accounting identity to behavioral irrelevance (`AGENTS.md §29`), we distinguish clearly between *nominal funding feasibility* and *macroeconomic market adjustments*:

- **What does not follow:** A refusal by China or other foreign holders to purchase Treasury securities does *not* make U.S. dollar payments impossible under unrestricted issuance (`Horizon.sequence`), nor does it remove the United States' capacity to originate dollar settlement balances.
- **What may follow (conditionally, depending on institutions and behavior):**
  1. Under statutory restrictions that bar direct Treasury-central-bank financing (`Capacity.blocked`), an abrupt drop in private and foreign bids can reduce auction clearing prices $q$, raise yields on newly issued and rolling tranches (bounded on existing fixed lines by `Horizon.capped`), or create cash-management stress if debt ceilings bind (`Horizon.switches`).
  2. If foreign official holders instead retain liquid dollar balances, shift into non-Treasury dollar assets, or sell dollars in foreign-exchange markets, portfolio rebalancing can alter Treasury term premia, exchange rates, import prices, and domestic inflation pressures (`Horizon.realGap`; Investigation 011 `audits/mathematical-audit.md` shortage and flight runs).
  3. If the central bank caps yields by purchasing securities and expanding reserve liabilities, the public sector replaces long-duration debt with overnight base liabilities—shifting exposure toward reserve remuneration and potential goods- or FX-market demand if idle capacity is exhausted (Investigation 011, Section "Purchases can change the harm").

### 4.3 What Has *Not* Yet Been Formally Verified: The Six-Agent International Frontier

Scientific rigor requires stating plainly where our machine-checked proofs stop. **We have not yet constructed a dedicated Lean 4 model of the complete international transaction chain.**

Specifically, while `Journal.lean` verifies exact double-entry conservation across five domestic sectors (Treasury, Central Bank, Commercial Bank, Saver/Taxpayer, Supplier) for six integer transaction flows, a complete formalization of the U.S.–China transaction chain requires at least **six interacting institutional agents** across two currency jurisdictions:

1. **Chinese exporters** (delivering real goods, receiving renminbi deposits from Chinese commercial banks, and generating foreign-currency export receipts);
2. **American importers** (paying dollar deposits through U.S. commercial banks to settle trade invoices);
3. **Domestic and foreign commercial banks** (clearing cross-border dollar correspondent balances and domestic renminbi deposits);
4. **The Federal Reserve** (operating commercial-bank reserve accounts, the Treasury General Account, and foreign official custody/repo accounts);
5. **The People's Bank of China (PBOC)** (purchasing dollar export proceeds against newly created domestic renminbi reserves/sterilization bills, and deciding whether to hold dollar balances or purchase U.S. Treasury securities); and
6. **The U.S. Treasury** (issuing securities, managing the TGA, and settling domestic and foreign coupon/redemption flows under statutory rules).

Extending `Journal.lean` and `Capacity.lean` to this six-agent, two-currency transition system—incorporating exchange-rate conversion entries, Fed foreign custody accounts, PBOC sterilization, and cross-border legal/sanctions constraints—is a clearly defined next formalization target rather than a completed proof.

---

## 5. Competing Economic Traditions and the Empirical Record

### 5.1 Fair Comparison of Theoretical Formulations

Our formal results do not vindicate any single school of economic thought wholesale; rather, they locate the exact assumptions separating competing formulations examined in Investigations 011 and 012 (`audits/economic-audit.md`):

- **Modern Monetary Theory / Neo-Chartalism (Tymoigne and Wray, 2013; Nersisyan and Wray, 2020):** Tymoigne and Wray explicitly isolate conversion promises, distinguish voluntary political default from technical impossibility, and acknowledge positive U.S. Treasury balances and overdraft restrictions while treating institutional rules as changeable. Our `Horizon.sequence` and `Capacity.route` verify the nominal mechanism under timely joint fiscal-monetary access ($I_{\text{access}}$). Conversely, `Capacity.blocked` and `Capacity.timing` confirm that an unconditional claim about *current operating procedures* cannot be deduced from currency-issuance power alone without separately proving that no statutory cap or timing lag can bind before a deadline.
- **Post-Keynesian Institutional Critique (Lavoie, 2013):** Lavoie argues that consolidating the Treasury and central bank obscures operational sequences when the Treasury holds a separate account subject to overdraft prohibitions. `Capacity.lostDecision` and `Journal.consolidated` provide a machine-checked confirmation of this structural point: identical consolidated external balance sheets can correspond to opposite payment feasibility depending on internal access rules. At the same time, Lavoie's critique is compatible with substantial effective policy space whenever timely coordinating facilities exist (`Capacity.route`).
- **Mainstream Strategic-Default and Fiscal-Rates Literature (Aguiar et al., 2013; Laubach, 2003; Engen and Hubbard, 2004; De Grauwe, 2011):** Aguiar et al. analyze how a nominal sovereign balances the costs of inflation against explicit default when credibility is imperfect; De Grauwe contrasts stand-alone currency issuers with monetary-union members lacking a national lender of last resort; Laubach (2003) and Engen and Hubbard (2004) estimate conditional interest-rate responses to projected debt and deficits (roughly 3–5.3 basis points per percentage point of debt-to-GDP in baseline specifications). These frameworks address *behavioral pricing, credibility, and strategic choice*—questions that remain entirely open even after nominal funding feasibility (`Horizon.sequence`) is proved.

### 5.2 Summary of Empirical and Institutional Evidence

Investigations 011 and 012 examined primary institutional records and historical time series across five jurisdictions to test how the formal distinctions map onto economic reality (`EMP-011-1`–`6`, `EMP-012-1`–`7`):

| Episode / Jurisdiction | Monetary Regime | Key Verified Documentary and Empirical Observations | Mapping to Formal Results |
|---|---|---|---|
| **United States (Dec 2011 – Jan 2017)** | National floating issuer ($I_{\text{float}}$); statutory debt ceiling and Fed §14(b) restrictions | Following Romney's Dec 2011 warning, 1,000 daily 10-year Treasury par yields during Obama's second term ranged from **1.37% to 3.04%** (never approaching Italy's Nov 2011 7.56% spike). All 61 nominal 10-year auctions covered announced amounts. FY2016 net interest was \$240bn versus the Aug 2011 CBO projection of \$407bn despite higher public debt (\$14.17tn vs. \$12.84tn). | Refutes deterministic extrapolation from debt projections to yield crises (`CEX-011-F`); one historical realization does not calibrate subjective ex-ante odds. |
| **United States (Spring 1979 & May–July 2023)** | Same | In spring 1979, ~4,000 retail Treasury checks (~\$122m) were delayed while book-entry wires continued (`U9–U10`). In May 2023, Treasury warned ordinary cash and headroom could run out by June 5 (`U5`); June 1 opening cash (\$48,512m) fell to \$22,892m closing (`D2`) before Congress suspended the limit on June 3 (`U6`); July 11 aggregate bill redemptions of \$133,486m settled normally (`D2`). | Demonstrates credible *conditional institutional risk* under standing rules (`Capacity.blocked`, `Horizon.switches`), without an observed exhaustion of every sovereign route. |
| **United Kingdom (2008–09 & April 2020)** | National floating issuer ($I_{\text{float}}$) with explicit Ways and Means overdraft facility | On April 9, 2020, HMT and BoE announced a temporary extension of the Ways and Means facility (`K1`). All 53 weekly 2020 readings stayed at £370m (`D3`), whereas the same series reached £19,892m on Dec 31, 2008 (`D6`). | Illustrates explicit institutional access (`Capacity.route`); weekly stock data can miss intraday draws and cannot measure counterfactual market behavior without the backstop. |
| **Ghana (Feb–July 2023)** | National currency issuer (cedi) with statutory central-bank advance limits (Act 612 / Act 918) | During the 2023 Domestic Debt Exchange Programme, cedi note `GHGGOG062613` due Feb 20, 2023 had principal still pending in March (`G7`) and reported paid by July 10 (`G8`). | Documents actual domestic-currency payment delay and restructuring under statutory/programme constraints; whether all emergency options were legally exhausted remains empirically unresolved (`Q-012-1`). |
| **Euro Area: Greece (2015) & Italy (2011)** | Monetary union members (TFEU Art. 123 & 128); no unilateral national euro issuance | Italy paid up to 7.56% in Nov 2011 while maintaining market access; Greece missed an IMF SDR repayment on June 30, 2015 (`E3`) and cleared arrears via an EU bridge loan in July (`E4`). | Lies outside the $I_{\text{float}}$ domain (union constraint plus SDR denomination); illustrates why euro-area dynamics do not transfer mechanically to stand-alone currency issuers. |
| **Cross-Country Screen (BoC–BoE 2025)** | Mixed regimes (1960–2024p) | 44 issuer rows record positive local-currency default stocks in the 2025 BoC–BoE workbook (`D1`). | Includes coercive exchanges and restructurings; supplies empirical leads rather than a count of involuntary funding exhaustion by cooperating $I_{\text{access}}$ issuers. |

Overall, the empirical record supports two balanced conclusions: (1) institutional restrictions on sovereign payment are operationally real (as seen in U.S. debt-limit standoffs and statutory central-bank limits), and (2) no historical record reviewed establishes a case in which a fully cooperating national issuer of a floating nonconvertible currency exhausted every lawful, timely domestic payment route solely for want of bond buyers.

---

## 6. Verification Ledger, Epistemic Classification, and Prohibited Transitions

### 6.1 Summary Ledger of Machine-Checked Results

Table 3 consolidates the formally verified propositions across Investigations 011 and 012, recording exact Lean declarations, file locations, verified axiom footprints, and epistemic classifications.

| Economic Proposition | Lean Declaration(s) | File & Lines | Audited Axiom Set | Epistemic Classification | Key Scope Boundary |
|---|---|---|---|---|---|
| Securities sales are unnecessary for nominal payment under unrestricted issuance | `Horizon.sequence`, `SovereignPaymentCapacity.sequence`, `Capacity.route` | `Forecast.lean#L63-L69`; `SovereignPaymentCapacity.lean#L13-L19`; `Capacity.lean#L62-L64` | `[propext, Quot.sound]` | Formally verified conditional mathematical theorem | Assumes domestic denomination, unrestricted timely issuance, and working settlement rails. |
| Issuer can meet successive payments despite zero market proceeds | `Horizon.sequence`, `Journal.rollover`, `Journal.noCommonLimit` | `Forecast.lean#L63-L69`; `Journal.lean#L37-L45` | `[propext, Quot.sound]`; `[propext, Classical.choice, Quot.sound]`; none | Formally verified conditional theorem & quantifier separation | Covers any finite horizon; indefinite service requires renewable continuation, not a fixed cap. |
| Financial transactions satisfy double-entry accounting | `Capacity.books`, `Capacity.posting`, `Journal.allEntries`, `Journal.consolidated` | `Capacity.lean#L113-L132`; `Journal.lean#L17-L35` | `[propext, Classical.choice, Quot.sound]`; `[propext, Quot.sound]` | Accounting identity & formally verified theorem | Algebraic stock-flow conservation; does not determine behavioral choices or legality. |
| Persistent deficits can coexist with a constant debt-to-GDP ratio | `Horizon.growing` | `Forecast.lean#L74-L81` | `[propext, Classical.choice, Quot.sound]` | Formally verified mathematical counterexample (`CEX-011-A`) | Specific zero-coupon doubling model (and written 5% model); assumes matching real growth and asset demand. |
| Government debt can grow without bound | `Horizon.unbounded`, `Horizon.terminal` | `Forecast.lean#L83-L86`, `#L96-L99` | `[propext, Classical.choice, Quot.sound]` | Formally verified mathematical counterexample | Refutes mandatory debt convergence/retirement from accounting alone; does not establish sustainability. |
| Institutional restrictions can prevent payment despite currency issuance capacity | `Capacity.issues`, `noAccess`, `institutional`, `blocked`, `timing`, `lostDecision`, `cutoff`, `Horizon.switches` | `Capacity.lean#L7-L18`, `#L58-L109`; `Forecast.lean#L45-L54` | None to `[propext, Classical.choice, Quot.sound]` | Formally verified conditional theorem & counterexamples (`CEX-012-A/B/C`) | Demonstrates legal and timing barriers in closed rule systems; does not exhaust all real-world emergency powers. |
| Nominal payment capacity does not guarantee real purchasing power or private stability | `Horizon.realGap`, `Horizon.balance`, `capped`, `below`, `sharp`, `grows`, `horizon` | `Forecast.lean#L12-L42`, `#L90-L93`, `#L101` | None to `[propext, Quot.sound]` | Formally verified counterexamples (`CEX-011-C/D`) & bounds | Price level and private asset losses are stipulated inputs, not an endogenous inflation or banking theory. |
| Multi-claim competition and imperfect foresight break naive aggregation | `Capacity.competing`, `Capacity.foresight` | `Capacity.lean#L134-L146` | `[propext, Classical.choice, Quot.sound]`; none | Formally verified counterexamples (`CEX-012-G/I`) | Shows pairwise feasibility does not imply joint feasibility and ex-post solutions do not imply robust strategies. |

*(All 31 declarations across `Forecast.lean`, `Capacity.lean`, and `Journal.lean`, plus `SovereignPaymentCapacity.lean`, were compiled with Lean 4.31.0 `-DwarningAsError=true` with zero `sorry`/`admit` and independently cross-checked by deterministic Python test suites documented in `verification/logs/lean.log`, `lean-second.log`, `journal.log`, and `replay.log`.)*

### 6.2 Guardrails Against Prohibited Epistemic Transitions

Because formal verification carries substantial rhetorical weight, we explicitly identify six invalid inferences that **do not** follow from our proofs:

1. *From `Horizon.sequence` to "current U.S. law permits unlimited Treasury spending without Congress or auctions":* False. `Capacity.blocked` and `Capacity.timing` explicitly prove that statutory prohibitions and timing lags can bind an otherwise unconstrained currency issuer.
2. *From `Horizon.sequence` to "deficits never cause inflation, currency depreciation, or interest-rate shocks":* False. `Horizon.realGap` and Investigation 011's stress simulations establish that nominal payment capacity coexists with real purchasing-power loss, exchange-rate pressure, and bond repricing.
3. *From `Horizon.growing` and `Horizon.unbounded` to "persistent deficits are always safe or optimal":* False. A mathematical counterexample refutes a universal impossibility claim; it establishes possibility under explicit assumptions, not empirical prevalence or policy optimality.
4. *From `Journal.allEntries` or Table 2 (the China \$100B asset swap) to "foreign investors have no effect on U.S. financial markets":* False. Accounting identities constrain balance-sheet changes without determining portfolio preferences, term premia, exchange rates, or macroeconomic equilibrium.
5. *From `Journal.consolidated` to "the Treasury and Federal Reserve operate as a single unconstrained actor":* False. `Capacity.lostDecision` formally proves that consolidation erases institutional decision rights that determine payment feasibility.
6. *From the absence of a U.S. sovereign crisis in 2013–2017 (`EMP-011-5`) to "zero crisis probability":* False. One realized macroeconomic path cannot falsify an unquantified ex-ante probability statement or rule out nonlinear regime shifts.

### 6.3 Open Questions and Next Formalization Targets

Four research priorities emerge directly from the verified boundaries of this paper:

1. **Six-agent international Lean model:** Formally verify a two-currency, six-agent stock-flow transition system (Chinese exporters, American importers, commercial banks, Federal Reserve, PBOC, and U.S. Treasury) incorporating trade settlement, FX conversion, Fed foreign custody accounts, and Treasury security swaps, building on `Journal.lean`.
2. **Intraday legal and operational authority:** Audit executable emergency payment alternatives under U.S., U.K., and Ghanaian statutory frameworks at fixed decision horizons (`Q-012-1`, `Q-012-2`).
3. **Endogenous portfolio, collateral, and exchange-rate feedback:** Link the formally verified accounting core to empirically identified behavioral estimates of Treasury supply elasticity, dealer balance-sheet constraints (`CEX-011-G`), and real resource capacity (`Q-011-2`–`Q-011-7`).
4. **Short-maturity bill issuance and zero-rate regimes:** Integrate the emerging results of Investigation 014 (`014-zero-rate-treasury-bills`, `THM-014-A`–`E`) examining 13-week Treasury bill rollovers, dealer intermediation, and central-bank secondary-market purchases.

---

## 7. Conclusion

What has been formally verified across Investigations 011 and 012 is both sharper and more disciplined than conventional fiscal language permits.

First, **a government with unrestricted, timely access to issuance of its own floating currency does not require a bond purchaser—domestic or foreign—to make a nominal payment** (`Horizon.sequence`, `Capacity.route`). Zero securities proceeds throughout any finite sequence of obligations remain mathematically compatible with full, uninterrupted nominal settlement.

Second, **a foreign official purchase of U.S. Treasury securities—such as a \$100 billion par transaction by China—is an exchange between dollar-denominated financial assets**, altering maturity, liquidity, and interest exposure while leaving total dollar financial assets from those positions unchanged and imparting no currency-creation technology to the United States.

Third, **formal verification cuts in both directions.** The same Lean verification suite that disproves universal claims of inevitable bond-market bankruptcy or exploding debt ratios (`Horizon.sequence`, `Horizon.growing`, `Horizon.unbounded`) also proves that institutional prohibitions and timing lags can block payment despite unbounded reserve-creation capacity (`Capacity.blocked`, `Capacity.timing`), that balance-sheet consolidation discards decisive legal rights (`Capacity.lostDecision`), and that nominal solvency guarantees neither real purchasing power nor private banking stability (`Horizon.realGap`, `Horizon.balance`).

Replacing the imprecise phrase *government borrowing* with operationally specific terms—distinguishing currency issuance, reserve balance creation, Treasury security issuance, purchases, redemptions, interest payments, and financial-asset exchanges—does not settle macroeconomic debates over inflation, fiscal sustainability, or optimal debt management. Rather, it clears away a persistent conceptual confusion so that those substantive institutional and empirical questions can be investigated on their actual merits.

---

## References and Verification Provenance

### Primary Project Artifacts and Machine-Checked Proofs

- **Investigation 011:** *Did the evidence in December 2011 justify Mitt Romney's warning?* ([011-government-deficits-and-sovereign-solvency.md](../investigations/011-government-deficits-and-sovereign-solvency/011-government-deficits-and-sovereign-solvency.md)), Lean proofs in [Forecast.lean](../investigations/011-government-deficits-and-sovereign-solvency/verification/lean/Forecast.lean), axiom log in [lean.log](../investigations/011-government-deficits-and-sovereign-solvency/verification/logs/lean.log), and manifest in [manifest.md](../investigations/011-government-deficits-and-sovereign-solvency/manifest.md).
- **Investigation 012:** *Can a government that issues its own currency ever be financially unable to meet obligations denominated in that currency?* ([012-own-currency-payment-capacity.md](../investigations/012-own-currency-payment-capacity/012-own-currency-payment-capacity.md)), Lean proofs in [Capacity.lean](../investigations/012-own-currency-payment-capacity/verification/lean/Capacity.lean) and [Journal.lean](../investigations/012-own-currency-payment-capacity/verification/lean/Journal.lean), axiom logs in [lean-second.log](../investigations/012-own-currency-payment-capacity/verification/logs/lean-second.log) and [journal.log](../investigations/012-own-currency-payment-capacity/verification/logs/journal.log), and manifest in [manifest.md](../investigations/012-own-currency-payment-capacity/manifest.md).
- **Standalone Extraction:** [SovereignPaymentCapacity.lean](../SovereignPaymentCapacity.lean) and [README.md](../README.md).
- **Upstream Reference Inspected (Read-Only):** Formal Economics repository, commit `0747db1a64949b3b1d744fa76eb46898fca7d518` (Mathlib revision `fabf563a7c95a166b8d7b6efca11c8b4dc9d911f`, noted for provenance only; no upstream imports used).

### Economic Literature and Institutional Sources Directly Examined in Investigations 011 and 012

- Aguiar, M., Amador, M., Farhi, E., & Gopinath, G. (2013). *Inflation Credibility and the Vulnerability to Sovereign Debt Crises*. Working paper, April 30, 2013 (`M4`).
- Austin, D. A. (2016). *Has the U.S. Government Ever "Defaulted"?* Congressional Research Service Report R44704, December 8, 2016 (`U9`).
- Bank of England & HM Treasury (2020). *HM Treasury and Bank of England Announce Temporary Extension to Ways and Means Facility*, April 9, 2020; Bank of England weekly balance sheet series `RPWB72A` (2008–2009 and 2020) (`K1–K4`, `D3`, `D6`).
- Beers, D., Ndukwe, O., & Berry, J. (2025). *BoC–BoE Sovereign Default Database, 2025 Update*. Bank of Canada Staff Analytical Note 2025-24, October 2025 (`D1`).
- Congressional Budget Office (2011). *The Budget and Economic Outlook: An Update*, August 2011, Table 1-7 (`F3`).
- De Grauwe, P. (2011). *The Governance of a Fragile Eurozone*. CEPS Working Document, May 2011 (`E9`, Investigation 011).
- Engen, E. M., & Hubbard, R. G. (2004). *Federal Government Debt and Interest Rates*. NBER Macroeconomics Annual (`E8`, Investigation 011).
- European Union (2008/2012). *Treaty on the Functioning of the European Union (TFEU)*, Articles 123 and 128; Council Regulation (EC) No 3603/93, Article 4 (`E1`, `E5`).
- Federal Reserve Board (2012/2020). *Federal Reserve Act §14(b)*; *How do the Federal Reserve's balance sheet measures since the financial crisis relate to the borrowing decisions of the federal government?* (FAQ, September 14, 2012); Federal Reserve Bank of New York *Treasury Rollovers FAQ* (May 6, 2020) (`U2`).
- Government Accountability Office (2015, 2023). *Debt Limit* (GAO-15-476, July 2015) and *FY2023 and FY2022 Schedules of Federal Debt* (GAO-24-106340, November 2023) (`U3`, `U6`).
- International Monetary Fund (2011, 2015). *Greece Fifth Review Press Release 11/440* (December 5, 2011); *Italy Article IV Consultation Staff Report CR 11/173* (June 2011); *Press Releases 15/310 and 15/344* (June 30 and July 20, 2015) (`F4`, `E3`).
- Laubach, T. (2003). *New Evidence on the Interest Rate Effects of Budget Deficits and Debt*. Finance and Economics Discussion Series, Board of Governors of the Federal Reserve System (`E8`, Investigation 011).
- Lavoie, M. (2013). The Monetary and Fiscal Nexus of Neo-Chartalism: A Friendly Critique. *Journal of Economic Issues*, 47(1), 1–32. doi:10.2753/JEI0021-3624470101 (`M3`).
- Nersisyan, Y., & Wray, L. R. (2020). *What MMT Is, and Why We Should Not Wait for the Next Crisis to Live Up to Our Means*. Levy Economics Institute, April 4, 2020 (`M2`).
- Republic of Ghana, Ministry of Finance & Bank of Ghana (2002–2023). *Bank of Ghana Act 612* (2002) and *Amendment Act 918* (2016); *Second Amended and Restated Exchange Memorandum* (February 3, 2023); Ministry of Finance notices of February 23, February 27, March 24, and July 10, 2023; Governor Ernest Addison Statement (August 21, 2023) (`G1–G8`).
- Romney, M. (2011). *Remarks at the Americans for Prosperity Conference, Washington, D.C.* (November 4, 2011, American Presidency Project); reported December 19, 2011 interview in Justin Sink (December 20, 2011, reproduced December 21, 2011) (`F1`, `EMP-011-6`).
- Tymoigne, É., & Wray, L. R. (2013). *Modern Money Theory 101: A Reply to Critics*. Levy Economics Institute Working Paper No. 778, November 2013 (`M1`).
- U.S. Department of the Treasury (2011–2023). *Daily Treasury Par Yield Curve Rates* (2011–2017); Secretary Janet Yellen *Debt Limit Letter* (May 26, 2023); *Daily Treasury Statements* (June 1 and July 11, 2023); *31 U.S.C. ch. 31* and *31 C.F.R. Part 357* (`F5`, `U3–U8`, `D2`).
