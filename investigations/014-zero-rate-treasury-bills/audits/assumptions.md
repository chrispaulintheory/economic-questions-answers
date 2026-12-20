# Translation, assumptions and proof guide

Revision 1 · 19 December 2026. [Prompt](../../../prompts/014-zero-rate-treasury-bills.md) · [Source register](../sources.md) · [Full Lean statements](../verification/lean/Bills.lean) · [Results](../verification/logs/lean.log)

## Translation decisions

| Original phrase | Selected test and why | Information added, omitted and consequences |
|---|---|---|
| “currency-issuing governments” | A monetary authority can create reserves for banks. Treat Treasury access separately, following 012. This permits an actual test of the alleged inference. | A unitary issuer with automatic fiscal access gives the stronger result by construction. Separate authority, willingness and timing can reverse it. No foreign obligations or fixed conversion promises. |
| “aren't funded by bonds” | Test dependence on long paper, on any marketable debt and on initial private reserves separately. Distinguish gross Treasury credits from consolidated net positions. | A bill is legally borrowing under U1. New issues credit Treasury. Resale does not enter its ledger. A model with no bill buyers is stronger than one with short paper only. A Treasury advance is a separate internal liability. |
| “all of its payments” | For any schedule of authorized nominal dollar amounts p, construct a single path covering every natural week and all generated redemptions. This prevents stopping just before maturity. | Introduces discrete common deadlines, exact dollar units, no credit risk after coverage, no intraday mismatches. New obligations may be entered at any date, including inherited coupons. Excludes legal authorization, interbank delivery failures, real goods and any requirement to retire the stock at infinity. |
| “permanent 0% interest rate” | Daily overnight options at zero, zero interest on reserves and bank bridge loans, par primary sales, no new coupons. The last condition on price is tested separately because overnight rates do not enter Treasury's principal identity. | Stronger than a target band. No inferred zero private risk spreads, secondary-market prices, legacy yields or inflation. Discount issuance requires a distinct proceeds stream in the cash equation. Annualization is immaterial at par. |
| “just 3 month t-bills” | Every new marketable security settles for face and pays face in week t+13. This captures a common US tenor (U7) and directly tests the strict reading. | M2's ceiling also permits shorter terms. The 13-week window would change with mixed terms. Old issues run off through p. No mandated conversion, immediate buyout or repricing. Earlier bills already outstanding at week 0 can enter p on their due dates. |

## Premises and tests

These assumptions are jointly sufficient in their named cases. No claim of minimality. Earlier ASM-012-1 through 7 and 9–11 motivate the distinctions among contracts, access, timing, cooperation and persistence.

| ID | Classification and role | Removing it or testing it against evidence |
|---|---|---|
| ASM-014-1 | Mathematical and accounting. Whole nonnegative units, freely usable cash, one deadline per week. | Signed residuals could hide arrears. Reconcile cash and debit timestamps and settlement denominations rather than weekly totals alone. U5. |
| ASM-014-2 | Institutional and operational. Receipts, sale cash and permitted draws available before due transfers. All covered transfers settle finally. | firstDeadline fails with delayed receipts from sale. Check bank charge, credit and creditor release times. U2, U5. |
| ASM-014-3 | Contractual. New par sales with exact 13-week face payoff. No preexisting model bills. Legacy payments preserved separately. | Inspect awards, holiday schedule, coupons and redemption files. E1 verifies two maturities and only one par price. |
| ASM-014-4 | Behavioral and institutional. The entire cap path is attainable, with unused balances retained. Unrestricted quantities for the special roll policy. | Aggregate ceilings alone fail under shared balance sheet or debt limits. Test firm executable bids at relevant prices and quantities across repeated auctions, including limits and collateral. U1, U5, U6. |
| ASM-014-5 | Institutional. Every modeled day reserves earn zero. Paid-in-full equivalent funding is continuously available at zero without risk or fees. The bank can borrow the full issue intraday. | Exclusion, collateral, risk or funding costs invalidate the equal outside options. Measure actual counterparties, access and net cost. U6, E2. This idealization is stronger than just announcing a rate. |
| ASM-014-6 | Behavioral. Eligible buyers accept weak break-even in the successful example, have capacity, and deposits remain available as funding. No capital, distribution or liquidity bottleneck. | A tied investor can refuse. parChoice tests costs and collateral services. Use actual inventories, haircuts, settlement flows and dealer limits. M2 alone does not establish this. |
| ASM-014-7 | Counterfactual institutional. Immediate, interest-free direct Treasury advances with no forced retirement or binding cap. Only for buyerIndependent, noSecurities and the credit comparison. | Set draws to zero and use auctionTest. U3–U4 warrant separate scrutiny of this power. A finite or expiring facility needs dated limits and any required repayment added to the obligations. |
| ASM-014-8 | Scope and initial conditions. Authorized domestic dollar payments, no quantitative debt constraint for the unrestricted example, renewability at every date. | Compare U1 headroom, gross issue timing and contractual terms. Any finite cap on the outstanding stock eventually binds for unending unit deficits in the zero-receipts example. A fixed terminal date requires a separate test of all remaining bills. |
| ASM-014-9 | Accounting. Bank represents a pooled sector, all new bills on its balance sheet. The posting example treats p and r as transfers and taxes recognized now. | A real creditor may use a different bank. Check interbank distributions and preexisting claims. Legacy principal decreases old debt rather than generating a new expense. No claim that this transfer journal is a complete account of legacy service. |

## Lean map

Line numbers refer to the saved revision of Bills.lean. All quantities are naturals except signed changes in postings. The zero function `noneSold` doubles as zero cash, receipt or draw flow depending on argument position.

- Lines 9–66. total sums the first n dates. redemption, extendWindow, turnover, windowMono and windowBound identify and bound outstanding principal. Extending the retrospective window by one at the opening of t+1 adds the issue due in week t.
- Lines 71–153. Pays and funded use exact gross conservation. ledger uses turnover. cashTest constructs the nonnegative residual, with both adjacent cutoff inequalities controlling subtraction. auctionTest uses windowMono and the all-cap witness. zeroTotal and noNewFunding remove channels. boundedFailure tests a fixed gross cap.
- Lines 157–201. roll recurses only on earlier weeks. rollRule, billsOnly, debtOutstanding and beforeFirstMaturity track the cohort and bound early weeks. failedRollover uses the necessary side of auctionTest at n=14.
- Lines 206–226. remaining and needed compute positive and negative parts separately. buyerIndependent applies for every realized sale path. noSecurities sets it to zero. minimumDraw is date-specific and conditional on the specified opening cash.
- Lines 232–278. bankBridge certifies the reserve guard, loan repayment and stock change. firstDeadline fails even when the whole issue path is shifted just once. overnightPrice expresses both outside options as bounds. permanent pairs a par quote on each day with one sale path satisfying every weekly cash equation and bridge. The two schedules can coexist. The quote does not cause the sale path.
- Lines 282–316. competitivePar assumes no positive profit opportunity and acceptance. parChoice and zeroFunding separate price, costs and demand. postings proves signed stock changes and cancels internal accounts. The accounting equalities alone impose no feasibility guards.

[Audit and checks](review.md) · [Register](../knowledge-register.md)
