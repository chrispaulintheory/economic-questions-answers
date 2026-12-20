# Zero Interest Rates, 13-Week Treasury Bills, and Sovereign Payment Mechanics: Formally Verified Results on Rollover Feasibility, Bank-Bridge Liquidity, and Direct Fiscal Credit

**Project:** Economic Questions and Answers (Synthesizing Investigation 014 and Follow-up Supplement)  
**Date:** December 19, 2026  
**Status:** Working Paper (Machine-Checked Mathematical Core; Institutional, Auction-Demand, and Macroeconomic Questions Scoped Separately)  
**Verification Toolchain:** Lean 4.31.0 (`68218e876d2a38b1985b8590fff244a83c321783`), `Std` only (no Mathlib dependency); Python 3.14.6; Node 16.13.0  
**Keywords:** Treasury bills, zero interest rate policy, Warren Mosler, sovereign payment mechanics, debt rollover, central bank liquidity, formal verification, Lean 4, double-entry accounting  
**JEL Classification:** E42, E58, E62, H63, C60

---

## Abstract

A prominent claim in neo-Chartalist and Modern Monetary Theory (MMT) policy discourse holds that currency-issuing governments "are not funded by bonds" and—in Warren Mosler's specific institutional proposal—that the United States could execute all scheduled nominal dollar obligations under a permanent zero-interest-rate policy while restricting new marketable Treasury issuance to three-month bills, supported by unlimited zero-interest central-bank credit for member banks. Drawing on thirty-two machine-checked Lean 4 theorems from Investigation 014 and its follow-up supplement in the *Economic Questions and Answers* project (28 theorems in `Bills.lean` and 4 theorems in `FedPurchases.lean`, compiled with warnings fatal and audited for foundational axioms) alongside 119,085 exact computational test cases, this paper isolates what is deductively provable from what remains institutionally or behaviorally open.

We establish six main results within explicitly specified discrete-time accounting models: (1) under par 13-week bill issuance without direct central-bank advances to Treasury, a feasible payment plan exists if and only if at every weekly cutoff cumulative obligations are covered by opening cash, cumulative receipts, and the rolling 13-week window of jointly executable gross issue caps (`Bills.auctionTest`); (2) for *any* schedule of authorized nominal payments, Treasury can pay indefinitely using exclusively 13-week bills at par from zero opening cash, zero receipts, and zero pre-existing bank reserves by pairing weekly issuance $s_t = p_t + m_t$ with an intraday zero-cost central-bank loan to the banking sector that is repaid the same day out of government disbursements (`Bills.billsOnly`, `Bills.bankBridge`, `Bills.permanent`); (3) nevertheless, zero interest and par pricing do *not* by themselves guarantee refinancing—a single 13-week issue fails at maturity without renewal or replacement (`Bills.failedRollover`), any fixed positive weekly auction cap fails under persistent unit deficits (`Bills.boundedFailure`), and zero financing cost fails to guarantee par demand whenever holding costs exceed noncash benefits (`Bills.zeroFunding`); (4) dispensing with security buyers altogether requires a logically distinct institutional rule—timely, uncapped, interest-free direct credit to Treasury (`Bills.buyerIndependent`, `Bills.noSecurities`); (5) in a single-cutoff model incorporating Federal Reserve bill holdings and secondary-market bids, full par exchange of Fed-held maturities eliminates private retention requirements if and only if *both* primary settlement capacity and Fed resale capacity cover the new cash shortfall, whereas zero primary placement raises zero new cash regardless of the size of the Fed's secondary-market bid (`FedPurchases.cutoff`, `FedPurchases.zeroRetention`, `FedPurchases.noPlacement`); and (6) double-entry postings across Treasury, the central bank, a pooled banking sector, and recipients show that under fixed nominal payments, short bills versus reserves alter the composition of public liabilities without changing consolidated net financial claims—an accounting equivalence that establishes neither legal feasibility under current U.S. statutes nor macroeconomic equivalence regarding inflation, collateral markets, or exchange rates.

---

## 1. Introduction

Public and academic debates over sovereign debt management frequently collapse two distinct questions: (i) whether a sovereign currency issuer *must* sell long-term bonds or rely on pre-existing private savings to execute domestic-currency payments, and (ii) whether a specific operating regime—such as permanent zero interest rates paired with short-term Treasury bills—can sustain uninterrupted nominal settlement without direct central-bank lending to the Treasury.

In a January 2021 interview (Mosler, 2021, `M1`) and a July 2024 presentation at the University of Leeds (Mosler, 2024, `M2`), Warren Mosler outlined a concrete institutional package designed to test and operationalize this view: maintaining a permanent 0% overnight policy rate, providing unlimited zero-interest central-bank overdrafts to member banks, restricting new marketable Treasury issuance to a maximum maturity of three months (as an operational alternative to permitting a negative Treasury balance at the Federal Reserve), and having the Federal Reserve bid for longer-dated paper.

At first glance, the proposition *"currency-issuing governments aren't funded by bonds"* and the operational proposal *"pay all U.S. obligations using permanent 0% rates and 13-week Treasury bills"* appear to reinforce one another. Formal analysis reveals, however, that they are **logically distinct propositions** relying on different institutional mechanisms, different balance-sheet counterparties, and different failure modes. In particular, under ordinary U.S. accounting and statutory separation between the Treasury General Account (TGA) and commercial-bank reserve accounts, selling a 13-week Treasury bill *does* credit Treasury's spendable cash balance—even when the reserves used to purchase that bill were originated moments earlier by the Federal Reserve through a loan to the banking sector.

This paper presents a self-contained academic synthesis of Investigation 014 and its follow-up supplement (`014-zero-rate-treasury-bills`), extending the formal payment-capacity framework of Investigations 011 and 012 (Economic Questions and Answers Project, 2026) from exogenous single-horizon obligations to **endogenous rolling debt maturities** and **primary/secondary central-bank intermediation**. Following the project's multi-layer epistemic discipline, every proposition is separated into its natural-language statement, semantic translation, explicit premises, machine-verified deduction, computational cross-check, institutional correspondence, and open empirical questions.

The paper makes five contributions:

1. **Exact characterization of bills-only rollover feasibility:** We formalize a discrete weekly par-bill ledger in Lean 4 (`Bills.lean`) and prove a necessary and sufficient cutoff criterion (`Bills.auctionTest`) showing that repeated refinancing cannot accumulate net bill funding beyond the rolling 13-week stock of outstanding issues.
2. **Formal verification of the zero-reserve bank-bridge mechanism:** We prove constructively (`Bills.billsOnly`, `Bills.bankBridge`, `Bills.permanent`) that for any finite nominal payment schedule, a bills-only, zero-interest system can operate indefinitely from zero opening Treasury cash and zero pre-existing bank reserves when banks have zero-cost intraday central-bank liquidity and continue accepting bills at par—simultaneously refuting the claim that pre-existing private reserves or long-term bonds are mathematically necessary.
3. **Formal refutation of unconditional zero-rate sufficiency:** Through four machine-checked counterexamples (`Bills.failedRollover`, `Bills.boundedFailure`, `Bills.firstDeadline`, `Bills.zeroFunding`), we prove that neither zero overnight rates, nor zero-cost bank funding, nor positive but bounded weekly auction demand suffices to guarantee continuous payment or par acceptance.
4. **Logical separation of bills-only continuation from buyer-independent fiscal credit:** We prove (`Bills.buyerIndependent`, `Bills.noSecurities`, `Bills.minimumDraw`) that eliminating dependence on market buyers requires an explicit direct-credit power for Treasury, and extend the model in `FedPurchases.lean` (`cutoff`, `zeroRetention`, `noPlacement`) to separate central-bank rollover exchanges and secondary-market bids from primary cash settlement.
5. **Institutional and empirical grounding:** We map the model's nine formal assumptions (`ASM-014-1` through `ASM-014-9`) directly against U.S. statutes, Treasury auction regulations, Federal Reserve operating rules (`U1–U7`), the 1942–1947 Federal Reserve bill-buying record (`EMP-014-4`), and two exact October 2015 91-day U.S. Treasury auction observations (`E1–E2`, `EMP-014-3`), delineating precisely which operational and macroeconomic questions remain unresolved.

---

## 2. Semantic Audit and Primary-Source Scope

### 2.1 Mosler's Proposal and Attribution Discipline

Primary-source inspection confirms that Warren Mosler articulated the key ingredients of this policy combination, while requiring careful separation between his published remarks and our independent mathematical formalization (`EMP-014-1`):

- **Mosler (2021, `M1`):** In Episode 157 of *Macro N Cheese* (page dated January 29, 2021; published transcript around 00:35:09–00:35:39), Mosler discusses allowing a negative Treasury balance at the Federal Reserve and proposes restricting new Treasury issuance to three-month bills as a practical substitute. *(Source note: One nearby transcript sentence refers to eliminating three-month bills, inconsistent with the repeated restriction to three-month bills and the subsequent answer; we adopt the repeated reading corroborated by `M2`. The original audio was not independently authenticated.)*
- **Mosler (2024, `M2`):** Draft slides presented at the University of Leeds (July 15–17, 2024, pp. 1–2 and 7) specify four elements: (i) a permanent 0% policy interest rate, (ii) unlimited zero-interest central-bank overdrafts for **member banks**, (iii) a maximum maturity of three months for new Treasury securities, and (iv) a Federal Reserve bid for longer-dated securities (while noting that private loan pricing can still reflect credit risk).

Crucially, `M2` grants unlimited zero-cost overdrafts to **member banks**, not directly to the Treasury, and caps maturity at *up to* three months rather than requiring exclusively 13-week bills. Our formal model tests the stricter 13-week-only benchmark—retaining legacy debt service intact rather than modeling a mandatory buyback—and introduces explicit weekly trading, timing, and balance-sheet rules. Those mathematical equations and proofs are our own test of the underlying payment mechanics and are not attributed verbatim to Mosler.

### 2.2 Disaggregating "Funded by Bonds"

The natural-language claim that *"currency-issuing governments aren't funded by bonds"* admits at least five materially distinct interpretations (`DEF-014-1`). Conflating them produces persistent confusion across economic traditions. Table 1 records each interpretation alongside its formal verdict and epistemic classification.

| Natural-Language Interpretation | Formal Verdict | Epistemic Classification & Key Lean Witness |
|---|---|---|
| 1. Must Treasury sell new *long-term* bonds or notes to pay its bills? | **No (in the model).** | Refuted conditionally via constructive witness using only 13-week bills (`Bills.billsOnly`, `Bills.permanent`); legacy obligations remain payable in $p_t$. |
| 2. Do primary security sales provide Treasury with spendable cash? | **Yes.** | Accounting inflow in the model (`Bills.Pays`, `Bills.postings`) and documented feature of ordinary U.S. operations (`31 U.S.C. §3104`, `U1–U2`). Secondary resales do not credit Treasury. |
| 3. Must the private sector already possess pre-existing reserves to buy the bills? | **No (in the model).** | Refuted conditionally via intraday central-bank lending to the banking sector (`Bills.bankBridge`). Bank participation as buyer remains required. |
| 4. Can the combined public sector dispense with *all* new security sales, even if everyone refuses to buy? | **Conditionally yes** under direct Treasury credit; **refuted** without it. | Formally verified under direct Treasury advances (`Bills.buyerIndependent`, `Bills.noSecurities`); refuted under a binding cash constraint with no replacement (`Bills.failedRollover`, `Bills.boundedFailure`). |
| 5. Do bills-only and direct-credit regimes have identical real effects or immediate U.S. legal authority? | **Unresolved.** | Open institutional and empirical questions (`Q-014-1`–`Q-014-3`); accounting identities do not establish legal feasibility or macroeconomic equivalence. |

### 2.3 Explicit Translation Decisions

Translating the research question into a discrete-time formal system involves five deliberate modeling choices (documented in full in `audits/assumptions.md`):

1. **Separated monetary and fiscal access:** Following Investigation 012 (`DEF-012-1`, `DEF-012-2`), central-bank reserve creation for banks is modeled separately from direct fiscal credit to Treasury. Assuming a unitary issuer by construction would beg the question of how a bills-only system operates when Treasury cannot overdraw its account.
2. **All authorized nominal payments:** The model quantifies over arbitrary nonnegative integer schedules $p : \mathbb{N} \to \mathbb{N}$ of domestic-currency obligations—including legacy coupons and principal—across every week $t \in \mathbb{N}$, preventing proofs that succeed merely by halting before the first bill matures. Real goods, foreign-currency promises, and terminal retirement of the debt stock at infinity are outside scope.
3. **Exact 13-week par bills (`DEF-014-2`):** Every new bill issued at week $t$ for face $s_t \in \mathbb{N}$ settles at par (proceeds $= s_t$), pays no coupon, and requires exact principal redemption $s_t$ at week $t + 13$. Mixed shorter tenors or discount issuance (where proceeds $q_t s_t < s_t$) would alter the rolling window and cash equation.
4. **Separated overnight rate and 13-week price:** A permanent 0% overnight quote is formalized independently of 13-week par pricing because the overnight rate does not enter Treasury's principal-redemption identity directly; par acceptance at 13 weeks requires separate arbitrage and holding-cost conditions.
5. **Nonnegative whole-unit cash conservation:** Representing closing cash as a natural number $c_{t+1} \in \mathbb{N}$ inside an exact equality rather than truncated subtraction prevents hidden overdrafts from masquerading as zero balances.

---

## 3. Double-Entry Anatomy: Following \$100 Through the Accounts

Before stating the general theorems, we trace a single authorized \$100 government transfer from an opening state in which **both Treasury and the banking sector hold zero available balances** (zero Treasury cash, zero bank reserves, zero tax receipts, zero legacy service, a willing pooled banking sector, and zero-cost central-bank liquidity). Table 2 records the ordered double-entry postings at Week 0.

| Ordered Operation (Week 0) | Treasury Cash (at Fed) | Bank Reserves (at Fed) | Bank Debt to Fed | 13-Week Bills Held by Bank | Recipient Deposit (at Bank) |
|---|---:|---:|---:|---:|---:|
| 0. Opening balances | 0 | 0 | 0 | 0 | 0 |
| 1. Fed lends 100 to bank (intraday, 0%) | 0 | 100 | 100 | 0 | 0 |
| 2. Bank buys new 13-week bill at par for 100 | 100 | 0 | 100 | 100 | 0 |
| 3. Treasury pays 100; bank credits recipient | 0 | 100 | 100 | 100 | 100 |
| 4. Bank repays Fed 100 | 0 | 0 | 0 | 100 | 100 |

Three structural facts emerge immediately from Table 2:

1. **Both narratives describe the same ledger:** Every reserve dollar used to purchase the bill was originated by the Federal Reserve in Step 1—no prior household saving or pre-existing bank reserve balance was needed. Simultaneously, the spendable cash in Treasury's account in Step 2 came strictly from selling the bill. At Step 4, the Fed loan is fully extinguished, the recipient holds a \$100 deposit, and the bank holds a \$100 Treasury bill as the matching public asset against its deposit liability.
2. **Week 13 is the decisive test:** Thirteen weeks later, the maturing bill requires a \$100 principal redemption while Treasury cash is zero.
   - *Case A (Par renewal):* If a willing bank repeats Steps 1–4—borrowing \$100 intraday from the Fed, buying a new \$100 13-week bill, receiving \$100 upon redemption of the old bill, and repaying the Fed—the system closes Week 13 with \$0 Treasury cash, \$0 bank reserves, \$0 Fed loan, \$100 recipient deposit, and a new \$100 bill due in Week 26. This cycle can repeat indefinitely.
   - *Case B (Refusal to buy, no direct credit):* If no buyer purchases a new bill at par and Treasury has no other cash source, Treasury holds \$0 against \$100 due and **payment fails**—despite zero interest and prior Fed liquidity.
   - *Case C (Direct Treasury advance):* If an institutional rule authorizes a timely \$100 zero-interest advance directly from the Fed to Treasury, Treasury redeems the old bill; the bank ends holding \$100 of reserves instead of a \$100 bill, and Treasury owes \$100 to the Fed. Under that stronger rule, Treasury could also have made the Week 0 payment without issuing any bill at all.
3. **Accounting identity versus institutional permission:** Across Cases A and C, consolidated public liabilities held by the private sector remain \$100 (matching the recipient's \$100 deposit), differing only in whether the bank holds a 13-week bill or reserve balances. Yet the internal accounts that cancel upon consolidation—Treasury's cash balance and Treasury's advance from the Fed—are precisely the accounts governing whether Step 2 requires a private buyer.

---

## 4. Formal Model and Machine-Verified Theorems (`Bills.lean`)

All twenty-eight theorems in `investigations/014-zero-rate-treasury-bills/verification/lean/Bills.lean` were verified in **Lean 4.31.0** (commit `68218e876d2a38b1985b8590fff244a83c321783`) with `lean -DwarningAsError=true` and `set_option autoImplicit false`, importing only Lean's bundled `Std` library (no Mathlib dependency). Read-only inspection of the upstream *Formal Economics* repository (commit `0747db1a64949b3b1d744fa76eb46898fca7d518`) confirmed no existing sovereign bill-rollover, bank-bridge, or auction-cutoff formalization; all declarations were constructed independently. Every theorem was audited via `#print axioms` (`verification/logs/lean.log`), depending solely on subsets of Lean's three standard foundational axioms (`propext`, `Quot.sound`, `Classical.choice`), with zero `sorry`, `admit`, `axiom`, `unsafe`, `opaque`, or `native_decide` declarations.

### 4.1 Discrete-Time Accounting Primitives and Stock-Flow Conservation

Let $\text{Flow} := \mathbb{N} \to \mathbb{N}$ denote weekly sequences of nonnegative whole monetary units indexed from inception $t = 0$, and let `noneSold` denote the identically zero flow $t \mapsto 0$. For any flow $f \in \text{Flow}$ and horizon $n \in \mathbb{N}$, define:

- **Cumulative flow** $\text{total}(f, n) := \sum_{t=0}^{n-1} f(t)$ (recursively `total f 0 = 0`, `total f (t+1) = total f t + f t`; `Bills.lean#L12-L14`);
- **Scheduled maturity** $\text{dueAfter}(s, k, t) := s(t - k)$ if $k \le t$ and $0$ otherwise, with 13-week maturity $\text{mature}(s, t) := \text{dueAfter}(s, 13, t)$ (`L16-L17`);
- **Rolling stock** $\text{window}(s, k, t)$ summing at most the $k$ issues preceding week $t$ back to inception (`L20-L23`), and outstanding 13-week bill stock $\text{stock}(s, t) := \text{window}(s, 13, t)$ (`L24`).

**Lemma 1 (Redemption, Stock Turnover, and Rolling Window Bounds — `Bills.redemption`, `extendWindow`, `turnover`, `windowMono`, `windowBound`, `beforeFirstMaturity`).**  
For all flows $s, \text{cap} \in \text{Flow}$ and all $b, k, t, n \in \mathbb{N}$:
1. $\text{mature}(s, t+13) = s(t)$ (`L26-L27`).
2. $\text{stock}(s, t+1) + \text{mature}(s, t) = \text{stock}(s, t) + s(t)$ (`turnover`, `L43-L46`, proved from `extendWindow`, `L29-L41`).
3. If $\forall u,\, s(u) \le \text{cap}(u)$, then $\text{window}(s, k, t) \le \text{window}(\text{cap}, k, t)$ (`windowMono`, `L48-L55`).
4. $\text{window}(u \mapsto b, k, t) \le k \cdot b$ (`windowBound`, `L57-L66`).
5. For every $n \le 13$, $\text{stock}(s, n) = \text{total}(s, n)$ (`beforeFirstMaturity`, `L179-L187`).

Now let $o \in \mathbb{N}$ be opening Treasury cash, $r$ collected receipts, $p$ authorized payments due (including legacy debt service, excluding redemptions of newly modeled 13-week bills), $s$ new 13-week bills sold at par, $a$ direct central-bank advances to Treasury, and $c$ Treasury opening cash by week. Define the **paid-path predicate** (`Bills.lean#L71-L73`):

$$\text{Pays}(o, r, p, s, a, c) :\iff c(0) = o \;\land\; \forall t \in \mathbb{N},\; c(t+1) + p(t) + \text{mature}(s, t) = c(t) + r(t) + s(t) + a(t).$$

Because $c(t+1) \in \mathbb{N}$ appears on the left-hand side of an exact equality, every week's cash outflow $p(t) + \text{mature}(s, t)$ is guaranteed not to exceed available inflows $c(t) + r(t) + s(t) + a(t)$ (`Bills.funded`, `L75-L78`).

**Theorem 1 (Cumulative Stock-Flow Identity and Exact Cash Feasibility — `Bills.ledger`, `Bills.cashTest`, `Bills.postings`).**  
1. *(Cumulative Ledger Identity — `ID-014-1`, `Bills.ledger`, `L82-L90`)*: If $\text{Pays}(o, r, p, s, a, c)$ holds, then for every cutoff $n \in \mathbb{N}$,
$$c(n) + \text{total}(p, n) = o + \text{total}(r, n) + \text{stock}(s, n) + \text{total}(a, n).$$
2. *(Necessary and Sufficient Cash Test — `Bills.cashTest`, `L93-L108`)*:
$$(\exists c,\, \text{Pays}(o, r, p, s, a, c)) \iff \forall n \in \mathbb{N},\; \text{total}(p, n) \le o + \text{total}(r, n) + \text{stock}(s, n) + \text{total}(a, n).$$
3. *(Four-Sector Signed Posting Conservation — `Bills.postings`, `L303-L314`)*: For arbitrary integers $r, p, s, m, a, l \in \mathbb{Z}$ (where $r, p$ are taxes and transfers, $s, m$ bill issuance and maturity, $a$ permanent Treasury credit, and $l$ net central-bank lending to the banking sector), setting $\Delta\text{cash} = r + s + a - p - m$, $\Delta\text{reserves} = l + p + m - r - s$, $\Delta\text{bills} = s - m$, and $\Delta\text{deposits} = p - r$ yields simultaneously:
$$\begin{aligned}
\Delta\text{cash} &= \Delta\text{bills} + a + (r - p) && \text{(Treasury)}, \\
a + l &= \Delta\text{cash} + \Delta\text{reserves} && \text{(Central Bank)}, \\
\Delta\text{reserves} + \Delta\text{bills} &= \Delta\text{deposits} + l && \text{(Pooled Banking Sector)}, \\
\Delta\text{deposits} &= p - r && \text{(Recipient Sector)}, \\
\Delta\text{reserves} + \Delta\text{bills} - l &= p - r && \text{(Consolidated External Public Liabilities)}.
\end{aligned}$$

*Economic meaning of Theorem 1:* Repeated refinancing cannot create cumulative net bill funding beyond the outstanding 13-week stock $\text{stock}(s, n)$. Each new issue adds cash on its issue date, but thirteen weeks later its redemption removes an equal amount. Furthermore, `postings` confirms that holding transfers $p$ and taxes $r$ fixed, replacing direct Treasury advances $a$ with par bill sales $s$ leaves consolidated net private financial claims ($\Delta\text{reserves} + \Delta\text{bills} - l = p - r$) invariant while shifting private portfolios between reserves and 13-week bills.

### 4.2 Necessary and Sufficient Auction Condition (`THM-014-A`)

Suppose Treasury has no direct central-bank advances ($a \equiv 0$) and faces a jointly executable sequence of weekly par-sale ceilings $\text{cap} \in \text{Flow}$, meaning any sales sequence $s \le \text{cap}$ can be executed with unused cash retained costlessly (`ASM-014-4`). Define:

$$\text{AuctionPlan}(o, r, p, \text{cap}) :\iff \exists s\, c,\; (\forall t,\, s(t) \le \text{cap}(t)) \;\land\; \text{Pays}(o, r, p, s, \text{noneSold}, c).$$

**Theorem 2 (Exact Auction-Cap Cutoff Criterion — `THM-014-A`, `Bills.auctionTest`, `Bills.noNewFunding`).**  
For all $o \in \mathbb{N}$ and $r, p, \text{cap} \in \text{Flow}$:
1. *(Exact Auction Criterion — `Bills.auctionTest`, `L118-L131`)*:
$$\text{AuctionPlan}(o, r, p, \text{cap}) \iff \forall n \in \mathbb{N},\; \text{total}(p, n) \le o + \text{total}(r, n) + \text{stock}(\text{cap}, n).$$
2. *(Zero-Issuance Baseline — `Bills.noNewFunding`, `L134-L142`)*:
$$(\exists c,\, \text{Pays}(o, r, p, \text{noneSold}, \text{noneSold}, c)) \iff \forall n \in \mathbb{N},\; \text{total}(p, n) \le o + \text{total}(r, n).$$

*Proof sketch:* Necessity follows immediately from `ledger`, `zeroTotal` (`L115-L116`), and monotonicity of the 13-week window (`windowMono`). For sufficiency, selling at the full cap ($s := \text{cap}$) satisfies the condition of `cashTest`, which constructs the exact nonnegative cash carry $c(n) = o + \text{total}(r, n) + \text{stock}(\text{cap}, n) - \text{total}(p, n)$ at every cutoff $n$. $\square$

*Domain caveat:* `AuctionPlan` tests the **entire jointly executable plan**, including prefunding in early weeks. If selling more bills today reduces tomorrow's executable demand or consumes statutory debt-limit headroom, separately measured weekly ceilings need not form a jointly feasible sequence.

### 4.3 Indefinite 13-Week Continuation and the Zero-Reserve Bank Bridge (`THM-014-B`)

To test whether a sovereign can pay every authorized obligation forever using *exclusively* 13-week bills at zero interest—starting from zero Treasury cash, zero receipts, zero direct Treasury advances, and zero pre-existing bank reserves—define the causal rolling issuance strategy (`Bills.lean#L157-L159`):

$$\text{roll}(p, t) := p(t) + \begin{cases} \text{roll}(p, t - 13) & \text{if } 13 \le t, \\ 0 & \text{otherwise.} \end{cases}$$

By well-founded recursion on $t$, `roll` uses only current payments and earlier issues and satisfies $\text{roll}(p, t) = p(t) + \text{mature}(\text{roll}(p), t)$ (`rollRule`, `L161-L164`).

To model the pooled banking sector's intraday liquidity facility (Table 2), define the single-week **bank-bridge predicate** (`Bills.lean#L232-L234`):

$$\text{Bridge}(\text{issue}, \text{transfer}, \text{redemption}, \text{loan}) :\iff \text{issue} \le \text{loan} \;\land\; \text{transfer} + \text{redemption} \le \text{issue} \;\land\; (\text{loan} - \text{issue}) + \text{transfer} + \text{redemption} = \text{loan}.$$

Here the bank borrows `loan` intraday from the central bank at zero interest, purchases `issue` at par before Treasury spends (`issue ≤ loan`), receives `transfer + redemption` when Treasury pays recipients and redeems maturing bills, and ends the day with reserves equal to `loan`, permitting full same-day repayment.

To pair this weekly path with a permanent zero overnight interest rate, define mutually acceptable riskless overnight repayment under equal zero-cost outside options (`L256-L257`):

$$\text{overnight}(\text{principal}, \text{repayment}) :\iff \text{principal} \le \text{repayment} \;\land\; \text{repayment} \le \text{principal}.$$

**Theorem 3 (Indefinite Bills-Only Payment, Bank-Bridge Witness, and Permanent Zero-Rate Compatibility — `THM-014-B`, `Bills.billsOnly`, `debtOutstanding`, `bankBridge`, `overnightPrice`, `permanent`).**  
For *every* nominal payment schedule $p \in \text{Flow}$:
1. *(Zero-Cash, Zero-Receipt Bills-Only Path — `Bills.billsOnly`, `L166-L170`)*: $\text{Pays}(0, \text{noneSold}, p, \text{roll}(p), \text{noneSold}, \text{noneSold})$ holds; Treasury closes every week at zero cash while discharging every payment and every generated 13-week maturity.
2. *(Exact Debt Stock Growth — `Bills.debtOutstanding`, `L172-L177`)*: At every cutoff $n \in \mathbb{N}$, $\text{stock}(\text{roll}(p), n) = \text{total}(p, n)$.
3. *(Zero-Reserve Intraday Bank Bridge — `Bills.bankBridge`, `L236-L242`)*: At every week $t \in \mathbb{N}$, $\text{Bridge}(\text{roll}(p, t), p(t), \text{mature}(\text{roll}(p), t), \text{roll}(p, t))$ holds and $\text{stock}(\text{roll}(p), t+1) = \text{stock}(\text{roll}(p), t) + p(t)$.
4. *(Permanent Joint Witness — `Bills.permanent`, `L267-L275`)*: There exist a daily overnight quote function `quote : Nat → Nat → Nat` and a weekly bill schedule $s \in \text{Flow}$ such that:
   - $\forall \text{day}, \text{principal},\; \text{overnight}(\text{principal}, \text{quote}(\text{day}, \text{principal})) \land \text{quote}(\text{day}, \text{principal}) = \text{principal}$,
   - $\text{Pays}(0, \text{noneSold}, p, s, \text{noneSold}, \text{noneSold})$, and
   - $\forall t \in \mathbb{N},\; \text{mature}(s, t+13) = s(t) \land \text{Bridge}(s(t), p(t), \text{mature}(s, t), s(t))$.

*Critical epistemic qualification:* Theorem 3 **refutes** the claims that long-term bonds or pre-existing private reserves are mathematically required for continuous nominal settlement. Notice, however, what `permanent` assumes and does *not* prove: it shows that a permanent zero overnight quote and a continuing 13-week bills-only path can *coexist*, provided eligible buyers continue accepting arbitrary required volumes $\text{roll}(p, t)$ at par (`ASM-014-4`, `ASM-014-6`) and statutory borrowing authority expands with $\text{total}(p, n)$ (`ASM-014-8`). The overnight quote does *not* cause private buyers to bid.

### 4.4 Refuting Unconditional Zero-Rate Sufficiency: Four Counterexamples

To isolate the exact boundary of Theorem 3, `Bills.lean` formally verifies four counterexamples (`CEX-014-A`, `CEX-014-B`, `CEX-014-C`) and a pricing separation theorem (`THM-014-D`).

**Theorem 4 (Counterexamples to Unconditional Rollover, Bounded Demand, and Timing — `Bills.failedRollover`, `boundedFailure`, `firstDeadline`).**
1. *(Failed Rollover at Week 13 — `CEX-014-A`, `Bills.failedRollover`, `L192-L202`)*: Let $\text{once}(t) := 100$ if $t = 0$ and $0$ otherwise. A single par sale of $100$ at Week 0 covers the single payment of $100$ at every cutoff $n \le 13$ ($\forall n \le 13,\, \text{total}(\text{once}, n) \le \text{stock}(\text{once}, n)$), yet fails at maturity ($n = 14$): $\neg\text{AuctionPlan}(0, \text{noneSold}, \text{once}, \text{once})$.
2. *(Failure Under Any Fixed Positive Weekly Cap — `CEX-014-B`, `Bills.boundedFailure`, `L145-L153`)*: For *any* finite opening cash $o \in \mathbb{N}$ and *any* fixed weekly par auction ceiling $b \in \mathbb{N}$, persistent unit payments ($p \equiv 1$) with zero receipts cannot be sustained indefinitely: $\neg\text{AuctionPlan}(o, \text{noneSold}, (t \mapsto 1), (t \mapsto b))$. Specifically, because $\text{stock}(t \mapsto b, n) \le 13b$, even an optimal plan fails by cutoff $n = o + 13b + 1$.
3. *(Timing Sensitivity — `CEX-014-A`, `Bills.firstDeadline`, `L245-L251`)*: Shifting the feasible schedule $\text{roll}(\text{once})$ by a single week ($t \mapsto 0$ at $t=0$, $\text{roll}(\text{once})(t-1)$ thereafter) breaks feasibility immediately at Week 0 despite preserving identical rate and gross volume: $\text{AuctionPlan}(0, \text{noneSold}, \text{once}, \text{roll}(\text{once})) \land \neg\text{AuctionPlan}(0, \text{noneSold}, \text{once}, \text{shifted})$.

Next, define a buyer's weak break-even condition for holding a single bill of face value `face` purchased at `price` with 13-week funding cost `funding`, holding/balance-sheet cost `cost`, and noncash collateral/liquidity benefit `benefit` (`Bills.lean#L282-L283`):

$$\text{willing}(\text{face}, \text{price}, \text{funding}, \text{cost}, \text{benefit}) :\iff \text{price} + \text{funding} + \text{cost} \le \text{face} + \text{benefit}.$$

**Theorem 5 (Separation of Overnight Zero Rate from 13-Week Par Pricing — `THM-014-D`, `CEX-014-C`, `Bills.overnightPrice`, `competitivePar`, `parChoice`, `zeroFunding`).**
1. *(Overnight Pinning — `Bills.overnightPrice`, `L259-L262`)*: $\text{overnight}(\text{principal}, \text{repayment}) \iff \text{repayment} = \text{principal}$.
2. *(Frictionless Par Pinning — `Bills.competitivePar`, `L285-L289`)*: If no positive arbitrage profit exists ($\text{face} \le \text{price} + 0$) and a frictionless buyer accepts at zero funding cost ($\text{willing}(\text{face}, \text{price}, 0, 0, 0)$), then $\text{price} = \text{face}$.
3. *(Cost–Benefit Threshold at Par — `Bills.parChoice`, `L291-L294`)*: Under zero funding cost, $\text{willing}(\text{face}, \text{face}, 0, \text{cost}, \text{benefit}) \iff \text{cost} \le \text{benefit}$.
4. *(Zero-Funding Non-Sufficiency Counterexample — `CEX-014-C`, `Bills.zeroFunding`, `L296-L298`)*:
$$\neg\text{willing}(100, 100, 0, 1, 0) \;\land\; \text{willing}(100, 99, 0, 1, 0) \;\land\; \text{willing}(100, 100, 0, 1, 1).$$

*Economic interpretation:* Theorem 5 formalizes the exact gap between Mosler's zero-cost bank-overdraft facility (`M2`) and guaranteed par auctions. Even if funding costs are literally zero over the entire 13-week holding period, any positive uncompensated holding cost (such as regulatory leverage-ratio balance-sheet cost, operational fees, or opportunity friction exceeding collateral convenience yield) causes a rational buyer to lose money at par ($100$), restoring break-even only at a discount ($99$) or when a noncash benefit ($1$) offsets the cost. Moreover, even when $\text{cost} = \text{benefit} = 0$, a buyer at par is merely *indifferent*—indifference alone does not imply willingness to absorb unbounded quantities.

### 4.5 Buyer-Independent Payment Under Direct Treasury Credit (`THM-014-C`)

To establish the precise institutional rule that *does* make sovereign nominal payment independent of all security buyers—including a total buyer strike—define the recursive residual cash and shortfall-advance functions for arbitrary sales $s \in \text{Flow}$ (`Bills.lean#L206-L210`):

$$\begin{aligned}
\text{remaining}(o, r, p, s, 0) &:= o, \\
\text{remaining}(o, r, p, s, t+1) &:= \max\big(0,\, \text{remaining}(o, r, p, s, t) + r(t) + s(t) - (p(t) + \text{mature}(s, t))\big), \\
\text{needed}(o, r, p, s, t) &:= \max\big(0,\, p(t) + \text{mature}(s, t) - (\text{remaining}(o, r, p, s, t) + r(t) + s(t))\big).
\end{aligned}$$

**Theorem 6 (Buyer-Independent Payment and Minimal Direct Advance — `THM-014-C`, `Bills.buyerIndependent`, `noSecurities`, `minimumDraw`).**  
For all $o \in \mathbb{N}$ and all $r, p, s \in \text{Flow}$ (including $s \equiv 0$, or a sequence where private buyers participate at Week 0 and abandon every subsequent auction):
1. *(Universal Buyer Independence — `Bills.buyerIndependent`, `L212-L216`)*: $\text{Pays}(o, r, p, s, \text{needed}(o, r, p, s), \text{remaining}(o, r, p, s))$.
2. *(Zero-Security Payment — `Bills.noSecurities`, `L218-L220`)*: $\exists a\, c,\; \text{Pays}(o, r, p, \text{noneSold}, a, c)$.
3. *(Exact Minimal Draw — `Bills.minimumDraw`, `L222-L226`)*: For every $t, x \in \mathbb{N}$,
$$p(t) + \text{mature}(s, t) \le \text{remaining}(o, r, p, s, t) + r(t) + s(t) + x \iff \text{needed}(o, r, p, s, t) \le x.$$

Theorem 6 generalizes the finite-horizon shortfall theorem of Investigation 011 (`Horizon.sequence` / `SovereignPaymentCapacity.sequence`) to an infinite discrete-time horizon with **endogenous scheduled bill redemptions** (`mature s t`). Comparing Theorem 3 (`billsOnly`) against Theorem 6 (`noSecurities`) crystallizes the investigation's central structural finding: **dispensing with long-term bonds (Theorem 3) and dispensing with market buyers altogether (Theorem 6) are logically distinct institutional regimes.**

---

## 5. Follow-Up Analysis: What If the Federal Reserve Buys the Bills? (`FedPurchases.lean`)

A natural follow-up question arises immediately from Theorems 2–6:

> *"If bonds don't fund the USA, then why do we care if there's a shortage of buyers? The USA can buy its own bonds."*

Investigation 014's follow-up supplement (`fed-purchases.md` and `verification/lean/FedPurchases.lean`) formalizes this objection and demonstrates that **a shortage of private investors willing to *keep* bills is operationally distinct from a shortage of primary buyers able to *purchase and settle* bills at issue.**

### 5.1 Separating Four Balance-Sheet Operations

Table 3 contrasts four distinct ways central-bank purchases or exchanges interact with Treasury's cash balance at par.

| Operation at Par | Effect on Treasury Cash | Balance-Sheet Mechanism |
|---|---:|---|
| 1. Bank buys a new \$100 bill at auction | $+\$100$ | Bank swaps \$100 reserves for \$100 bill; Fed shifts liabilities from bank reserves to Treasury cash; Treasury owes \$100. |
| 2. Fed then buys that \$100 bill from the bank (secondary market) | $\$0$ | Bank receives \$100 reserves and surrenders the bill; Fed holds the bill and owes \$100 more reserves. Treasury now owes the Fed instead of the bank; **Treasury cash is unchanged.** |
| 3. Fed exchanges its maturing \$100 bill at par (SOMA rollover) | $\$0$ net | Maturing principal and new issue offset; Treasury avoids needing \$100 of fresh public cash for that principal, but gains **zero net cash** for new spending $p$. |
| 4. Hypothetical direct Fed subscription to a new \$20 issue for cash | $+\$20$ | Fed acquires a new claim and credits Treasury cash directly (analogous to `Bills.buyerIndependent`); bill and Treasury deposit cancel inside the consolidated public sector. |

Under the Federal Reserve Act §14(b)(1) (`U4`), Fed purchases of U.S. Treasury obligations are prescribed to occur in the open market (secondary market), as explained in the Board's September 14, 2012 FAQ (`U2`). Meanwhile, the New York Fed's *Treasury Rollovers FAQ* (reflecting the October 29, 2025 FOMC directive as well as earlier 2020 guidance, `EMP-014-4`) documents noncompetitive SOMA add-on exchanges of *maturing* Fed holdings at the auction price—a mechanism distinct from subscribing for arbitrary additional net cash financing. Historically, the FOMC's October 7, 1947 policy record (`EMP-014-4`) documents the wartime 1942 policy of buying offered Treasury bills at a posted $\frac{3}{8}\%$ rate (discontinued for bills issued from July 10, 1947), illustrating how a standing secondary-market Fed bid can incentivize dealers to bid at primary auctions even without intending to retain the bills.

### 5.2 Single-Cutoff Formal Model and Machine-Verified Theorems (`THM-014-E`)

Consider one payment cutoff under the par and timing assumptions (`FedPurchases.lean#L11-L14`). Let $c$ be opening cash plus receipts, $p$ non-bill payments due, $m$ maturing bill face value, and $r$ the portion of $m$ already held and actually exchanged at par by the Fed. Let $d$ be jointly attainable primary-market placement capacity, $h$ private capacity to retain newly issued bills outside the Fed, and $f$ secondary-market resale capacity to the Fed. Each unit of newly issued primary sales `issued` must either be retained outside the Fed (`held`) or resold to the Fed (`bought`):

$$\begin{aligned}
\text{CanSettle}(c, p, m, r, d, h, f) :\iff{}& r \le m \;\land\; \exists\, \text{issued},\, \text{held},\, \text{bought} \in \mathbb{N}, \\
& \text{issued} \le d \;\land\; \text{held} \le h \;\land\; \text{bought} \le f \;\land\; \text{issued} = \text{held} + \text{bought} \\
& \land\; p + m \le c + r + \text{issued}.
\end{aligned}$$

**Theorem 7 (Primary Placement, Private Retention, and Fed Resale Cutoff — `THM-014-E`, `FedPurchases.cutoff`, `zeroRetention`, `noPlacement`, `exampleCases`).**  
All four declarations in `FedPurchases.lean` pass Lean 4.31.0 verification with only `[propext, Classical.choice, Quot.sound]`:
1. *(Exact Single-Cutoff Criterion — `FedPurchases.cutoff`, `L17-L25`)*:
$$\text{CanSettle}(c, p, m, r, d, h, f) \iff r \le m \;\land\; p + m \le c + r + \min(d,\, h + f).$$
*(Formalized equivalently in Lean as $r \le m \land p + m \le c + r + d \land p + m \le c + r + h + f$.)*
2. *(Zero Private Retention Under Full Fed Exchange — `FedPurchases.zeroRetention`, `L29-L32`)*: Setting $r = m$ and $h = 0$,
$$\text{CanSettle}(c, p, m, m, d, 0, f) \iff p \le c + d \;\land\; p \le c + f.$$
If the Fed exchanges all maturing holdings and buys the full new issuance in the secondary market, **zero private retention ($h = 0$) suffices**—provided *both* primary settlement capacity $d$ and Fed secondary capacity $f$ cover the remaining cash shortfall $p - c$.
3. *(Primary-Placement Bottleneck — `FedPurchases.noPlacement`, `L36-L39`)*: Setting $r = m$ and $d = 0$,
$$\text{CanSettle}(c, p, m, m, 0, h, f) \iff p \le c.$$
With zero primary placement, full rollover exchange of maturing bills leaves only opening cash $c$ available for new payments $p$, **regardless of how large the Fed's secondary-market bid $f$ is.**
4. *(Concrete Boundary Witnesses — `FedPurchases.exampleCases`, `L42-L48`)*: With $c = 0$ and $m = r = 100$:
   - Pure exchange suffices when $p = 0$: $\text{CanSettle}(0, 0, 100, 100, 0, 0, 0)$.
   - For $p = 20$, zero primary placement fails even with a secondary Fed bid of $1{,}000$: $\neg\text{CanSettle}(0, 20, 100, 100, 0, 0, 1000)$.
   - Placing $20$ and reselling $20$ to the Fed succeeds with zero private retention: $\text{CanSettle}(0, 20, 100, 100, 20, 0, 20)$, whereas lowering either $d$ or $f$ to $19$ fails.

*Qualification:* Theorem 7 refines `CEX-014-A` (which excluded Fed exchange) by showing that if the Fed already owns the maturing bill and exchanges it at par, a private refusal to hold bills no longer causes a rollover default on that principal. However, secondary-market purchases still never enter Treasury's cash account directly: raising new cash $p > c$ without statutory direct credit still requires functioning primary placement $d$ (and, in actual auctions, an established auction price for noncompetitive add-ons).

---

## 6. Independent Computational Verification

To guard against specification errors or subtle modeling mismatches between formal predicates and algorithmic search, Investigation 014 paired its Lean proofs with three independent computational verification harnesses (`verification/python/check.py`, `verification/python/fed_purchases.py`, and `verification/test-model.js` / `website/model.js`), using exact integer and rational arithmetic (no floating-point approximations or stochastic sampling):

1. **Exhaustive Forward State-Space Search vs. `Bills.auctionTest` (`check.py`, `check.log`):** Independently of the Lean proof, `viable()` explores every permissible weekly sale size $x \in \{0, \dots, \text{cap}_t\}$ while tracking explicit 13-element maturity queues. Across **40,960 exact finite test cases**—comprising 32,768 sparse 28-week schedules with 7 active dates (3,956 feasible) and 8,192 dense 4-week schedules including receipts—the brute-force state-space search matched the rolling-window cutoff inequality $\text{total}(p, n) \le o + \text{total}(r, n) + \text{stock}(\text{cap}, n)$ in **100% of cases**.
2. **Multi-Regime Balance-Sheet Reconciliation (`check.py`, `check.log`):** Four multi-week payment schedules—a single 100 transfer over 40 weeks, constant unit payments over 131 weeks, zero payments over 27 weeks, and a varying 1,040-week quadratic-modular schedule—were simulated across three regimes (*bank-bridge bills-only*, *direct Treasury credit*, and *switch to direct credit at Week 13*). Every week verified all five institutional accounting equations, exact queue-sum conservation, and identical terminal recipient deposits across all three regimes (100, 131, 0, and 19,744 respectively). In addition, **7,168 signed integer posting tuples** verified `Bills.postings` across positive and negative net bank lending.
3. **Exhaustive One-Date Fed-Purchase Enumeration (`fed_purchases.py`, `fed-enumeration.log`):** Independently of `FedPurchases.lean`, `fed_purchases.py` enumerated all $5^7 = \mathbf{78{,}125}$ integer combinations of $(c, p, m, r, d, h, f) \in \{0,1,2,3,4\}^7$ by searching over all $(x, y)$ with $0 \le y \le x \le d$, confirming exact agreement with `FedPurchases.cutoff`, `zeroRetention`, and `noPlacement` across all 78,125 cases (29,371 feasible).
4. **Interactive Experiment and Exact Historical Pricing (`test-model.js`, `check.py`, `interactive.log`, `browser.log`):** The companion browser rollover simulator (`website/index.html`) passed 1,536 configuration checks and 5 boundary maturity tests in Node 16.13.0 and responsive layout checks at 390px and 1230px in headless Chrome. Exact `fractions.Fraction` arithmetic verified the actual/360 pricing formula for two historical 91-day U.S. Treasury auctions (`auction-input.csv`).
5. **Automated Axiom Auditing:** Both Python scripts programmatically parsed `Bills.lean`, `FedPurchases.lean`, `lean.log`, and `fed-purchases.log`, asserting absence of `sorry|admit|axiom|unsafe|opaque|native_decide`, exact 1-to-1 correspondence between declared theorems and `#print axioms` reports, and containment of all transitive axioms within `{propext, Quot.sound, Classical.choice}`.

*(Note: Finite computational verification cannot prove universally quantified theorems; its role here is independent validation of the formal specifications, balance-sheet mechanics, and concrete historical arithmetic.)*

---

## 7. Institutional Mapping and Empirical Evidence

Mathematical validity within a stylized model does not establish legal authority or empirical behavior in the United States. Table 4 summarizes the investigation's nine formal assumptions (`ASM-014-1`–`ASM-014-9`) and maps each to the U.S. institutional or empirical test required to evaluate it.

| ID | Classification & Role in Formal Model | Institutional / Empirical Test (`U1–U7`, `E1–E2`) |
|---|---|---|
| `ASM-014-1` | Mathematical/accounting: whole nonnegative units, freely usable cash, one deadline per week. | Reconcile intraday debit/credit timestamps and settlement denominations rather than weekly aggregates (`U5`). |
| `ASM-014-2` | Operational: receipts, sale proceeds, and permitted advances settle before due transfers; funded transfers settle finally. | Delayed sale settlement breaks feasibility (`Bills.firstDeadline`); verify auction settlement and creditor release times (`U2`, `U5`). |
| `ASM-014-3` | Contractual: new bills settle at par and pay exact face in 13 weeks; legacy coupons/principal stay in $p_t$. | Inspect award prices, holiday-adjusted maturities, and legacy redemption schedules (`U7`, `E1`). |
| `ASM-014-4` | Behavioral/institutional: weekly cap path is jointly executable with costless cash carry; unbounded volume for `roll`. | Test firm executable bids across repeated auctions under balance-sheet, award, and statutory debt limits (`U1`, `U5`, `U6`). |
| `ASM-014-5` | Institutional: reserves earn 0%; unlimited riskless 0% intraday bank funding without collateral or fee frictions. | Contrast with current collateralized discount window, eligibility rules, and actual net funding spreads (`U6`, `E2`). |
| `ASM-014-6` | Behavioral: eligible buyers accept weak break-even at par with adequate balance-sheet and deposit capacity. | Measure dealer inventories, regulatory leverage costs, haircuts, and collateral services (`Bills.parChoice`, `M2`). |
| `ASM-014-7` | Counterfactual institutional: timely, uncapped, interest-free direct Treasury advances (used only in Theorem 6). | Counterfactual under ordinary U.S. practice; GAO documents lack of Fed overdraft lending authority to Treasury (`U3–U4`). |
| `ASM-014-8` | Scope: authorized domestic dollar obligations, expanding statutory debt headroom for `roll`, no terminal stock retirement. | Compare statutory debt-limit headroom (`31 U.S.C. §3101`) and gross issuance timing (`U1`). |
| `ASM-014-9` | Accounting: single pooled banking sector holds all new bills; `postings` treats $p, r$ as current transfers/taxes. | Account for interbank reserve distribution across heterogeneous banks and legacy principal amortization (`U2`, `U5`). |

### 7.1 U.S. Legal and Operational Structure (`EMP-014-2`)

- **Treasury bills as statutory borrowing (`U1`):** Under `31 U.S.C. §3104(a)–(b)`, Treasury bills are authorized borrowing instruments for government expenditures, subject to the statutory debt limit under `31 U.S.C. §3101(b)–(c)`. Treasury's debt-limit explanation explicitly distinguishes statutory borrowing authority from previously enacted payment obligations. Any indefinite expansion of $\text{stock}(\text{roll}(p), n) = \text{total}(p, n)$ in Theorem 3 therefore requires continuing statutory headroom (`ASM-014-8`).
- **Separated Fed accounts and prohibition on planned overdrafts (`U2`, `U3`):** Federal Reserve balance-sheet documentation (`U2`) separates depository-institution reserve balances from the Treasury General Account (TGA): lending to banks creates reserves, whereas Treasury disbursements transfer balances from the TGA to banks. The Government Accountability Office (`GAO-15-476`, July 2015, p. 8 & n. 8, `U3`) states that Treasury cannot plan on overdrafts given the lack of Federal Reserve lending authority to Treasury. Direct fiscal credit (`ASM-014-7`, Theorem 6) is therefore counterfactual under ordinary U.S. operating procedures.
- **Open-market restriction and SOMA rollovers (`U4`, `EMP-014-4`):** Federal Reserve Act §14(b)(1) restricts Fed purchases of U.S. obligations to the open market. Noncompetitive rollover of maturing SOMA holdings (`FRBNY Treasury Rollovers FAQ`) reinvests existing principal at the auction-determined price rather than providing an unlimited direct cash subscription.
- **Auction award ceilings, dealer expectations, and discount-window collateral (`U5`, `U6`):** Under `31 C.F.R. §356.22(b)`, ordinary competitive awards to a single bidder are capped at 35% of the offering amount less reportable net long position—meaning our pooled single-bank witness (`ASM-014-9`) cannot literally represent one competitive bidder under standing regulations. Primary dealers (`U6`) are expected to bid pro rata at reasonably competitive prices relative to when-issued rates, which supplies no binding guarantee to absorb arbitrary quantities at par. Similarly, the Federal Reserve's discount window (`U6`) requires eligible collateral and differs in terms, eligibility, and pricing from Mosler's proposed unlimited zero-interest member-bank overdraft facility (`ASM-014-5`).

### 7.2 Two Historical 91-Day Auction Observations (`E1–E2`, `EMP-014-3`)

To test par pricing and price variation in actual U.S. 13-week bill auctions under a near-zero policy target, Investigation 014 transcribed and computationally verified two October 2015 Treasury Auction Results (Table 5; `verification/auction-input.csv`, `check.py`):

| Auction Date | CUSIP | Issue → Maturity (Days) | High Discount Rate | Median Rate | Verified Price per \$100 (Actual/360) | Accepted Face Value (USD) | SOMA Award | FOMC Target Range (`E2`) |
|---|---|---|---:|---:|---:|---:|---:|---|
| Oct 13, 2015 | `912796GX1` | Oct 15, 2015 → Jan 14, 2016 (91) | 0.000% | 0.000% | **100.000000** | \$20,000,513,500 | \$0 | 0–0.25% |
| Oct 19, 2015 | `912796GY9` | Oct 22, 2015 → Jan 21, 2016 (91) | 0.015% | 0.000% | **99.996208** | \$26,000,105,100 | \$0 | 0–0.25% |

Both auctions settled with zero Federal Reserve awards during the identical 0–0.25% FOMC target range (reaffirmed September 17 and October 28, 2015, `E2`), with exact rational verification $100 - r \cdot (91/360)$ matching published six-decimal prices. Notably, on October 19 the *median* rate remained 0.000%, yet the *high* accepted discount rate cleared at 0.015%, yielding a sub-par price of 99.996208—demonstrating why inspecting only median quotes can misclassify auction clearing prices.

*Evidentiary scope:* These two deliberately selected records establish that (i) a 91-day U.S. Treasury bill has actually cleared at exact par (\$100) without Fed primary purchases, and (ii) clearing prices can vary slightly below par even within an unchanged near-zero policy band. Because the 2015 regime featured a nonzero-width target range with explicit scope for future liftoff and conventional multi-maturity issuance, these observations **neither prove nor refute** whether a credible permanent 0% peg paired with unlimited bank liquidity could sustain par clearing across the entire U.S. marketable debt stock.

---

## 8. Complete Verification Ledger, Guardrails, and Open Questions

### 8.1 Master Ledger of Machine-Checked Declarations

Table 6 consolidates all thirty-two formally verified Lean 4 declarations across `Bills.lean` (28) and `FedPurchases.lean` (4), together with their audited axioms, knowledge-register IDs, and exact epistemic boundaries.

| Knowledge ID / Theme | Lean Declaration(s) | File & Lines | Audited Axiom Footprint | Epistemic Classification & Scope Boundary |
|---|---|---|---|---|
| `ID-014-1` Stock-flow & 4-sector accounting | `redemption`, `extendWindow`, `turnover`, `windowMono`, `windowBound`, `beforeFirstMaturity`, `funded`, `ledger`, `postings` | `Bills.lean` `#L26-90`, `#L179-187`, `#L303-314` | `propext` to `[propext, Classical.choice, Quot.sound]` | Accounting identity & formally verified theorem; transfer-only journal in `postings`; no behavioral causality. |
| `THM-014-A` Exact cash & auction-cap cutoffs | `cashTest`, `zeroTotal`, `auctionTest`, `noNewFunding` | `Bills.lean` `#L93-142` | `propext` to `[propext, Quot.sound]` | Formally verified conditional truth; requires jointly executable weekly caps with costless cash retention (`ASM-014-1`–`4`). |
| `THM-014-B` Indefinite 13-week bills & zero-reserve bank bridge | `rollRule`, `billsOnly`, `debtOutstanding`, `bankBridge`, `permanent` | `Bills.lean` `#L161-177`, `#L236-242`, `#L267-275` | `[propext, Quot.sound]` to `[propext, Classical.choice, Quot.sound]` | Formally verified conditional truth; refutes necessity of long bonds and pre-existing reserves; assumes unlimited par acceptance and statutory headroom (`ASM-014-1`–`6`, `8`–`9`). |
| `THM-014-C` Buyer-independent direct Treasury credit | `buyerIndependent`, `noSecurities`, `minimumDraw` | `Bills.lean` `#L212-226` | `[propext, Quot.sound]` to `[propext, Classical.choice, Quot.sound]` | Formally verified conditional truth; counterfactual institutional power (`ASM-014-7`), distinct from ordinary U.S. rules (`U3`). |
| `THM-014-D` & `CEX-014-C` Rate pinning vs. par demand | `overnightPrice`, `competitivePar`, `parChoice`, `zeroFunding` | `Bills.lean` `#L259-262`, `#L285-298` | `[propext, Quot.sound]` to `[propext, Classical.choice, Quot.sound]` | Formally verified conditional truth & counterexample; proves zero funding cost does not force par acceptance when `cost > benefit`. |
| `CEX-014-A` & `CEX-014-B` Rollover, timing & fixed-cap failures | `failedRollover`, `firstDeadline`, `boundedFailure` | `Bills.lean` `#L145-153`, `#L192-202`, `#L245-251` | `[propext, Quot.sound]` | Formally verified mathematical counterexamples; refute unconditional refinancing under zero rates, delayed settlement, or fixed positive caps. |
| `THM-014-E` Fed rollovers & secondary purchases | `cutoff`, `zeroRetention`, `noPlacement`, `exampleCases` | `FedPurchases.lean` `#L17-48` | `[propext, Classical.choice, Quot.sound]` | Formally verified conditional truth (single cutoff); separates private retention (`h`) from primary placement (`d`) and Fed secondary bids (`f`). |

### 8.2 Guardrails Against Prohibited Epistemic Transitions

Because machine-checked proofs can easily be over-interpreted in policy debate, six invalid inferences must be explicitly barred:

1. *From `Bills.permanent` to "the United States can immediately switch to permanent 0% rates and 13-week bills under current law":* **Invalid.** `Bills.permanent` assumes unrestricted statutory borrowing authority (`ASM-014-8`), zero-cost uncollateralized intraday bank liquidity (`ASM-014-5`), no binding single-bidder award cap (`U5`), and continuous par auction acceptance (`ASM-014-4`, `6`).
2. *From `Bills.bankBridge` to "Treasury does not borrow when it sells 13-week bills":* **Invalid.** Even when the Federal Reserve supplies 100% of the intraday settlement reserves, Treasury receives spendable cash via a primary debt issuance (`31 U.S.C. §3104`) that creates a binding 13-week maturity obligation; without subsequent renewal or direct credit, Week 13 fails (`Bills.failedRollover`).
3. *From `Bills.overnightPrice` and `Bills.competitivePar` to "setting a 0% policy rate guarantees investors will buy unlimited bills at par":* **Invalid.** `Bills.zeroFunding` explicitly refutes this claim whenever uncompensated holding costs are positive, and even frictionless break-even yields indifference rather than guaranteed volume.
4. *From `FedPurchases.zeroRetention` to "a standing Fed secondary-market bid eliminates the need for primary-market settlement":* **Invalid.** `FedPurchases.noPlacement` proves that if primary placement $d = 0$, even an arbitrarily large secondary Fed bid $f$ generates zero cash for new spending beyond opening cash $c$.
5. *From `Bills.postings` (consolidated net-claim invariance) to "bills-only financing and direct central-bank financing have identical macroeconomic effects":* **Invalid.** Accounting identities constrain balance-sheet stocks without identifying behavioral differences in collateral services, liquidity premia, interest-rate risk, inflation, exchange rates, or financial stability (`Q-014-3`).
6. *From the October 13, 2015 par auction (`912796GX1`) to "the entire U.S. debt stock can always roll at par at 0%":* **Invalid.** Two \$20–26 billion auctions inside a temporary 0–0.25% policy band cannot identify aggregate demand curves under a permanent 0% regime replacing all longer maturities.

### 8.3 Open Research Questions

Investigation 014 isolates three concrete empirical and institutional research priorities (`knowledge-register.md`):

- **`Q-014-1` (Executable par demand and dealer capacity):** How much 13-week bill volume could actually settle at par under a permanent zero-rate policy and unlimited member-bank liquidity? Addressing this requires bidder-level demand analysis, regulatory leverage-ratio and collateral-service pricing, and recognition that dealer bidding behavior is endogenous to the monetary regime.
- **`Q-014-2` (Daily U.S. transition mechanics and legal authority):** Replaying actual daily U.S. fiscal disbursements and legacy coupon/principal maturities against Treasury auction settlement calendars, intraday TGA floors, 35% award limits (`31 C.F.R. §356.22`), and statutory debt-limit headroom to determine exactly which legal provisions bind and which would require legislative or regulatory modification.
- **`Q-014-3` (Real and macroeconomic divergence between bills and reserves):** Holding nominal fiscal payments fixed, how do outcomes for collateral markets, private credit creation, wealth distribution, inflation, and exchange rates differ when the banking sector holds 13-week zero-rate bills versus zero-rate central-bank reserves?

---

## 9. Conclusion

Formal verification clarifies a longstanding debate over sovereign financing by separating three mechanisms that natural-language commentary habitually merges.

First, **long-term bonds and pre-existing private reserves are not mathematically necessary for uninterrupted nominal dollar payment.** Under zero-cost central-bank liquidity for banks and continuous par acceptance, a 13-week bills-only regime starting from zero Treasury cash and zero bank reserves can pay any authorized nominal expenditure stream indefinitely (`Bills.billsOnly`, `Bills.bankBridge`, `Bills.permanent`). In that exact sequence, the central bank originates the settlement reserves that purchase the government's own debt, and the bank's intraday loan is retired the same day out of government payments.

Second, **a bills-only regime still relies on primary security sales and recurring refinancing.** Treasury's spendable balance is still credited by bill proceeds, cumulative net bill funding is strictly bounded by the rolling 13-week window of executable sales (`Bills.auctionTest`), and neither zero overnight rates nor costless bank funding mathematically guarantees that buyers will absorb arbitrary issues at par (`Bills.failedRollover`, `Bills.boundedFailure`, `Bills.zeroFunding`). Eliminating dependence on market buyers altogether requires a separate institutional power—direct, timely, uncapped public credit to Treasury (`Bills.buyerIndependent`, `Bills.noSecurities`)—while secondary-market central-bank bids can eliminate private *retention* requirements only so long as primary-market *placement* remains operative (`FedPurchases.cutoff`, `FedPurchases.zeroRetention`, `FedPurchases.noPlacement`).

Third, **mathematical possibility settles nominal cash arithmetic, not real economics or U.S. statutory readiness.** What remains decisive for evaluating Warren Mosler's full proposal is no longer whether the double-entry mechanics close—they do, as verified across thirty-two Lean theorems and 119,085 exact computational cases—but whether auction participation, dealer balance-sheet capacity, statutory frameworks, and price stability would hold under the proposed institutional transition.

---

## References and Verification Provenance

### Primary Project Artifacts and Machine-Checked Proofs

- **Investigation 014 Core Report:** *Could the US pay every dollar bill at zero interest with only 13-week Treasury bills?* ([investigation.md](../investigations/014-zero-rate-treasury-bills/investigation.md)), [executive-summary.md](../investigations/014-zero-rate-treasury-bills/executive-summary.md), [audits/assumptions.md](../investigations/014-zero-rate-treasury-bills/audits/assumptions.md), [audits/review.md](../investigations/014-zero-rate-treasury-bills/audits/review.md), [knowledge-register.md](../investigations/014-zero-rate-treasury-bills/knowledge-register.md), [sources.md](../investigations/014-zero-rate-treasury-bills/sources.md), and [manifest.md](../investigations/014-zero-rate-treasury-bills/manifest.md).
- **Investigation 014 Follow-up Supplement:** *What if the Fed buys the bills?* ([fed-purchases.md](../investigations/014-zero-rate-treasury-bills/fed-purchases.md)).
- **Lean 4 Proofs and Axiom Logs:** [Bills.lean](../investigations/014-zero-rate-treasury-bills/verification/lean/Bills.lean) (28 theorems, [lean.log](../investigations/014-zero-rate-treasury-bills/verification/logs/lean.log)) and [FedPurchases.lean](../investigations/014-zero-rate-treasury-bills/verification/lean/FedPurchases.lean) (4 theorems, [fed-purchases.log](../investigations/014-zero-rate-treasury-bills/verification/logs/fed-purchases.log)).
- **Computational Harnesses and Interactive Experiment:** [check.py](../investigations/014-zero-rate-treasury-bills/verification/python/check.py) ([check.log](../investigations/014-zero-rate-treasury-bills/verification/logs/check.log)), [fed_purchases.py](../investigations/014-zero-rate-treasury-bills/verification/python/fed_purchases.py) ([fed-enumeration.log](../investigations/014-zero-rate-treasury-bills/verification/logs/fed-enumeration.log)), [auction-input.csv](../investigations/014-zero-rate-treasury-bills/verification/auction-input.csv), [website/index.html](../investigations/014-zero-rate-treasury-bills/website/index.html), and [interactive.log](../investigations/014-zero-rate-treasury-bills/verification/logs/interactive.log).
- **Prior Project Dependencies:** Economic Questions and Answers Project (2026), *Sovereign Payment Capacity, Institutional Access, and the Semantics of "Government Borrowing"* ([sovereign-payment-capacity-and-government-borrowing.md](sovereign-payment-capacity-and-government-borrowing.md)); Investigation 011 ([011 executive summary](../investigations/011-government-deficits-and-sovereign-solvency/executive-summary.md)); Investigation 012 ([012 executive summary](../investigations/012-own-currency-payment-capacity/executive-summary.md)); standalone extraction [SovereignPaymentCapacity.lean](../SovereignPaymentCapacity.lean).
- **Upstream Reference Inspected (Read-Only):** Formal Economics repository, commit `0747db1a64949b3b1d744fa76eb46898fca7d518` (Lean 4.31.0; Mathlib revision `fabf563a7c95a166b8d7b6efca11c8b4dc9d911f`; no upstream imports used).

### Primary Policy, Institutional, Statutory, and Empirical Sources Examined

- **Federal Open Market Committee (1947).** *Record of Policy Actions*, October 7, 1947 (documenting the 1942 posted $\frac{3}{8}\%$ Treasury bill buying policy and its discontinuation for bills issued from July 10, 1947). Accessed December 19, 2026 (`EMP-014-4`).
- **Federal Open Market Committee (2015).** *Monetary Policy Statements*, September 17, 2015 and October 28, 2015 (reaffirming the 0–0.25% federal funds target range). Accessed December 19, 2026 (`E2`).
- **Federal Reserve Bank of New York (2020, 2025).** *Primary Dealers* (auction expectations and eligibility criteria); *FAQs: Treasury Rollovers* (May 6, 2020 and October 29, 2025 directive on noncompetitive SOMA add-on exchanges). Accessed December 19, 2026 (`U4`, `U6`, `EMP-014-4`).
- **Federal Reserve Board.** *Federal Reserve Act §14(b)(1)* (open-market purchases of U.S. obligations); *Federal Reserve Liabilities* (depository-institution reserves and Treasury General Account); *The Discount Window* (primary credit and collateral requirements); *How do the Federal Reserve's balance sheet measures since the financial crisis relate to the borrowing decisions of the federal government?* (FAQ, September 14, 2012). Accessed December 19, 2026 (`U2`, `U4`, `U6`).
- **Mosler, W. (2021).** *Foundations with Warren Mosler*. Macro N Cheese, Episode 157, Real Progressives, page dated January 29, 2021 (published transcript, 00:35:09–00:35:39). Accessed December 19, 2026 (`M1`).
- **Mosler, W. (2024).** *How to Deep Six/Bin Off the Financial Sector* (Draft slides). University of Leeds, July 15–17, 2024, pp. 1–2 and 7. Accessed December 19, 2026 (`M2`).
- **U.S. Congress.** *31 U.S.C. §3104(a)–(b)* (Treasury bills) and *31 U.S.C. §3101(b)–(c)* (public debt limit), via Cornell LII. Accessed December 19, 2026 (`U1`).
- **U.S. Department of the Treasury.** *31 C.F.R. §356.22(b)* (35% competitive award limit) and *§356.25(a)–(c)* (settlement methods), via Cornell LII; *Debt Limit* overview; *TreasuryDirect Treasury Bill FAQs* and *Understanding Pricing and Interest Rates* (actual/360 discount basis); *Treasury Auction Results* for CUSIP `912796GX1` (October 13, 2015) and CUSIP `912796GY9` (October 19, 2015). Accessed December 19, 2026 (`U1`, `U5`, `U7`, `E1`).
- **U.S. Government Accountability Office (2015).** *Debt Limit: Market Response to Recent Impasses Underscores Need to Consider Alternative Approaches*. GAO-15-476, July 2015, printed p. 8 and n. 8 (PDF p. 15). Accessed December 19, 2026 (`U3`).
