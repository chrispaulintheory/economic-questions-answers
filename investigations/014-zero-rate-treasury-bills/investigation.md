# Could the US pay every dollar bill at zero interest with only 13-week Treasury bills?

**Yes, in a specified monetary system.** A bank can borrow newly created reserves, buy a Treasury bill, receive the proceeds back through government payments and repay the bank loan. This can repeat indefinitely if banks keep accepting the paper at face value and the necessary powers and settlement arrangements persist. Treasury can start with no money, and the bank can start with no reserves. **Treasury still uses the sale proceeds.** Eliminating the need for a buyer requires another way to get dollars into the payment process whenever cash runs short.

[Experiment with a failed rollover](website/index.html) · [Read the Lean proof](verification/lean/Bills.lean) · [Check the run](verification/logs/lean.log) · [Source details](sources.md)

## Original English proposition

The [question](../../prompts/014-zero-rate-treasury-bills.md) asks whether “currency-issuing governments aren't funded by bonds” and whether the US could make all payments at a permanent zero rate with only three-month bills. These are different propositions. The focus here is authorized nominal dollar payments. An exchange of dollars for goods, foreign currency or gold at promised prices raises other questions.

Warren Mosler did propose this combination. In a [2021 interview](https://realprogressives.org/mnc-podcast-ep/episode-157-foundations-with-warren-mosler/) he discusses permitting a negative Treasury balance, then suggests a three-month issuance limit as a practical substitute. His [2024 Leeds slides, p. 7](https://moslereconomics.com/wp-content/uploads/2024/11/How-to-Deep-Six_Bin-Off-the-Financial-Sector-DRAFT.pdf#page=7) add unlimited free central bank credit for **member banks** and a Fed bid for longer securities. The bank line is important. It does not give Treasury the same credit line. We test his payment intuition independently. The explicit trading rules and proofs below are ours.

## Semantic interpretation and verdict

| What might “funded by bonds” mean? | Finding and classification |
|---|---|
| Does Treasury have to sell new long-term bonds or notes? | **No in the model.** A conditional, formally verified example uses only 13-week bills. Outstanding contracts remain payable. |
| Do primary sales provide Treasury with spendable cash? | **Yes.** An accounting inflow in the model and a documented feature of ordinary US operations. Bills are debt too. A resale between investors has no such Treasury inflow. |
| Must the private sector already possess all the settlement balances? | **No.** The Fed can create them by lending to banks under the modeled facility. This proves possibility without pre-existing reserves. Bank participation still matters. |
| Can the combined public sector dispense with all new security sales, even if everyone refuses to buy? | **Conditionally yes.** The separate Treasury-credit rule delivers this result. It changes the available actions. With a binding cash constraint and no replacement, a guarantee based on currency issuance alone is refuted. |
| Do these regimes have identical real effects, or could the US switch immediately under existing authority? | **Unresolved.** The two paths have different claims, deadlines, counterparties and operational permissions. Neither institutional feasibility nor real equivalence follows from the proof. |

## Follow $100 through the accounts

Assume one authorized $100 transfer, no cash or taxes, no legacy service, a willing banking sector, and zero-cost facilities. A reserve is a bank’s balance at the Fed. A deposit here is the recipient’s balance at the bank. Treasury has a separate balance at the Fed.

| Ordered operation | Treasury cash | Bank reserves | Bank debt to Fed | Bills held by bank | Recipient deposit |
|---|---:|---:|---:|---:|---:|
| Opening | 0 | 0 | 0 | 0 | 0 |
| Fed lends 100 to bank | 0 | 100 | 100 | 0 | 0 |
| Bank buys a new bill for 100 | 100 | 0 | 100 | 100 | 0 |
| Treasury pays, bank credits recipient | 0 | 100 | 100 | 100 | 100 |
| Bank repays Fed | 0 | 0 | 0 | 100 | 100 |

The reserves came from the Fed. The cash in Treasury’s account came from selling the bill. Both descriptions fit the same sequence. The bank has acquired a public asset against its new deposit liability. No prior household saving was required in this example.

**Week 13 is the test.** The old bill now requires $100. If a new buyer pays $100, the bank loan can again be taken and repaid. Treasury redeems the old bill, the deposit stays at $100 and the remaining bill is due in week 26. If no buyer appears, cash is zero and $100 is due. With no other source the payment fails. With a timely $100 Treasury advance, redemption succeeds, the bank holds $100 in reserves instead of a bill, and Treasury owes the Fed $100. Starting with that authority, Treasury could also have paid the recipient without ever issuing a bill.

## Mathematically defensible formulation

Take week 0 as inception. Each date is one funding and payment deadline. Use nonnegative whole monetary units and one new maturity, 13 weeks. All amounts on a given date are finite. Let

- `p[t]` be payments due, including old debt service and excluding redemptions of bills we are about to issue.
- `r[t]` be collected receipts, `s[t]` new face sold at par, `a[t]` direct credit to Treasury, and `c[t]` opening cash.
- `m[t]` be zero until week 13 and `s[t−13]` thereafter. A bill issued for $100 promises exactly $100, once. Old coupons do not disappear.

A paid path has `c[0] = o` and satisfies at **every** week

```text
c[t+1] + p[t] + m[t] = c[t] + r[t] + s[t] + a[t].
```

Nonnegative cash forbids a hidden overdraft. The model assumes that receipts, sales and authorized advances clear before the payment cutoff and that a funded payment reaches its creditor. Multiple deadlines inside a week would need separate checks. Nothing in the equation compels a buyer or grants a legal power.

### 1. The precise auction condition

Write P(n), R(n) and A(n) for sums over weeks 0 through n−1. Let B(n) be the face sold during the last 13 of those weeks, using zero before inception. One more week adds its issue and removes its maturity. Summing or using induction gives the identity

```text
c[n] + P(n) = o + R(n) + B(n) + A(n).
```

**Treasury can pay without direct advances if and only if, at every cutoff, cumulative payments are covered by initial cash, receipts and bills that can still be outstanding.** Here is the exact domain. Suppose executable par sales in week t are capped at b[t], and selling the entire sequence of caps is jointly possible, with idle proceeds retained free of charge. Let W(n) sum the last 13 caps. A successful sale plan exists exactly when

```text
P(n) ≤ o + R(n) + W(n)  for every n.
```

Necessity follows since B(n) ≤ W(n). For sufficiency sell the caps and carry the nonnegative residual as cash. The stock recursion gives the required payment equation. This is a test of the whole plan, including early sales. If an issue today reduces tomorrow's demand or uses scarce borrowing authority, separately measured caps may fail to form a feasible sequence. For a specified feasible sale path use its actual B(n) instead. Without sales or advances set both to zero.

### 2. A continuing path with only bills

For any payment stream p, take zero initial cash, zero receipts and zero direct Treasury advances. Sell exactly

```text
s[t] = p[t] + m[t].
```

Only the present obligation and earlier issues enter the decision. Treasury closes every week at zero. A bank loan equal to s[t] before the purchase can be repaid that day out of p[t] + m[t]. Outstanding face equals all payments P(n) to date in this case. This single rule handles every finite date, including every maturity it generates. It requires continuing access to willing buyers, bank liquidity and authorization for the growing stock. It has no terminal date at which the whole stock must vanish.

A permanent zero **overnight** quote is consistent with this path. In the idealized market a lender can keep zero-interest reserves and a borrower has an equivalent unlimited zero-cost Fed alternative. With no risk, fees or other differences, mutually acceptable repayment is at least and at most the amount lent. This pins the quote by assumption about outside options. It does not require any overnight trades. The 13-week par price is a **separate** condition. With certain payment, frictionless locked-in free funding, no positive arbitrage profits and a willing buyer, the price is par. At par the frictionless buyer is indifferent. Neither willingness to take unlimited quantities nor loan demand follows.

### 3. A stronger result about refusing to buy

Change the rules to allow immediate interest-free public credit to Treasury without a quantitative limit, expiry or scheduled repayment. For arbitrary sales, including zero in every week, advance

```text
a[t] = max(0, p[t] + m[t] − c[t] − r[t] − s[t]).
```

Carry any surplus. This is the smallest sufficient draw given that week's cash and sales. It works even if everyone exits after the first auction. The rule shifts the financing claim to the Fed. Consolidating Treasury and the Fed cancels the Treasury account and the advance, while reserves and privately held bills remain. The canceled entries still matter for which operations are permitted.

## Counterexamples

- **Rollover.** A single sale of 100 covers a single payment of 100 through week 12. Week 13 fails without another source. This refutes an unconditional guarantee even with par pricing and no interest.
- **Positive but bounded demand.** With one unit due every week and no receipts, a fixed weekly cap b permits at most 13b outstanding. By the first o + 13b + 1 weeks, even an optimal plan fails. An arbitrary fixed positive cap cannot sustain permanent deficits in this system.
- **Timing.** Shift the successful auction path one week later. The first payment immediately fails with zero opening cash.
- **Pricing.** If holding a 100 bill costs the buyer 1 and gives no extra benefit, free funding still leaves a loss at 100. At 99 the buyer breaks even. One dollar of noncash benefit restores break-even at par. This is a behavioral example, not a measured spread.

## Verification status

[Lean 4.31.0](verification/lean/Bills.lean) checked 28 theorems using Std. [Transitive axiom reports](verification/logs/lean.log) contain only standard foundations. See permanent, auctionTest, boundedFailure, failedRollover, noSecurities and buyerIndependent. [Python](verification/python/check.py) compared a forward search with the cutoff condition in 40,960 exact finite cases, reconciled four balance sheets and checked two historical prices. [Results](verification/logs/check.log) and [replay](README.md) are available. Testing examples does not prove a universal claim. The formal payment predicate certifies cash feasibility given settlement conventions.

## Empirical status

US statutes treat bills as borrowing for authorized expenses. [31 USC §3104](https://www.law.cornell.edu/uscode/text/31/3104) permits them, and [Treasury's debt-limit explanation](https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/debt-limit) distinguishes borrowing authority from existing obligations. The [Fed describes separate cash and reserve accounts](https://www.federalreserve.gov/monetarypolicy/bst_frliabilities.htm). [GAO, p. 8 n. 8](https://www.gao.gov/assets/680/671817.pdf#page=15) documents the constraint against relying on Treasury overdrafts. A direct line is counterfactual here. [Dealer expectations](https://www.newyorkfed.org/markets/primarydealers) concern competitive bidding. They supply no guarantee of an arbitrary quantity at par. The [discount window requires collateral](https://www.federalreserve.gov/monetarypolicy/discountrate.htm), and [auction award limits](https://www.law.cornell.edu/cfr/text/31/356.22) also matter. The example's single bank represents a pooled banking system.

Two 91-day auctions illustrate the distinction. On [October 13, 2015](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2015/R_20151013_1.pdf) Treasury sold at 100 per 100 face. On [October 19](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2015/R_20151019_2.pdf) it sold at 99.996208, a 0.015% annual discount rate. Both fell within the same 0–0.25% policy range. This documents a par sale and price variation under a low target range. Neither auction tests a credible permanent point target of zero or a wholesale change of maturity structure. See the [source register](sources.md) for policy dates and limits.

## Economic and causal significance

A private buyer may be essential to Treasury's payment route even when public institutions originate every reserve dollar used in the purchase. Holding payments fixed, free short bills can change the form of public liabilities without changing net financial claims in this example. Describing those claims does not establish that the assets have identical liquidity, collateral use, distribution or macroeconomic effects. This is a mechanism and an accounting comparison. No causal effect on inflation, output, exchange rates, welfare or crisis probability has been estimated.

## What we now know

The stock of outstanding bills, the timing of access to settlement balances and the willingness to hold bills at par do different work. Long maturities are dispensable for the constructed path. All new securities are dispensable under the alternative credit rule. The two results are logically distinct.

## What we still do not know

Whether investors would accept every issue at par, how auctions and bank collateral would work in stress, and what legal changes the full package would need remain open. The model allows a rising stock indefinitely. It gives no guarantee of purchasing power or terminal debt retirement.

## Dependencies

[011](../011-government-deficits-and-sovereign-solvency/executive-summary.md) and the [root example](../../SovereignPaymentCapacity.lean) motivate the shortfall rule. [012](../012-own-currency-payment-capacity/executive-summary.md) separates issuance from timely access. This investigation supplies a maturity schedule and separates loans to banks from credit to Treasury. It leaves the prior evaluation of Romney's forecast unchanged. The nonoccurrence of a forecast event cannot identify its original probability.

## Recommended subsequent investigation

Replay actual daily US payments and legacy debt service against auction settlement calendars, bank funding and debt-limit headroom. Estimate par demand at the required quantities, distinguishing prices from quantities and announced auctions from proceeds actually received.

## Research limitations

No intraday US payment file, complete legal opinion, transition simulation or demand estimate was obtained. Timing, eligible instruments, price rules, credit access and account finality are stipulated. Weekly aggregation, bank pooling and exogenous receipts exclude important frictions. The [assumption audit](audits/assumptions.md) and [self-review](audits/review.md) specify tests and unresolved exceptions. No independent external review has been conducted.
