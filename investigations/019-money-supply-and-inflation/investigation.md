# Does increasing the money supply necessarily cause inflation?

**No.** A larger money balance need not lead to another purchase. Even if it does, sellers may deliver more goods at the old price. And the same dollars can bid up prices when there are fewer goods to buy. The more informative question is how a particular operation changes spending, output and prices compared with what would have happened without it.

[Experiment](website/index.html) · [Summary](executive-summary.md) · [Source record](sources.md) · [Replay](README.md) · [Findings](knowledge-register.md)

## Original English proposition

[Investigation 019](prompt.md) asks whether increasing money necessarily causes inflation. It begins with a US government that pays on time, sets the overnight rate permanently at zero and issues only 13-week bills. If the Fed buys those bills after payment, **who can now bid more for goods?**

## Semantic interpretation and verdict

Money might mean currency, reserve balances, their broader base measure, bank deposits or M2. An increase could be a single addition, permanent step or continuing growth. Inflation here means an increase in a specified goods and services index. A single jump changes the level. A continuing rise is a different claim. Acceleration means a higher inflation rate. Calling monetary expansion itself inflation settles a definition and leaves purchasing power open.

|Question|Conclusion and status|
|---|---|
|Is more money sufficient for a price rise?|**No in general.** It is sufficient with fixed positive velocity and real output for matched transactions. This is a conditional theorem.|
|Is it necessary?|**No in general.** Less supply or higher turnover can raise prices. Fixed turnover and nondecreasing output make money growth necessary in that model.|
|Does duration matter?|**Yes.** A permanent step can raise prices once. Persistent positive average inflation requires positive average money growth in excess of output growth if turnover has zero trend. An average allows temporary reversals.|
|When does faster money growth cause higher inflation?|When a defined intervention increases nominal spending relative to the real amount supplied compared with the control, through specified decisions. A clearing model below gives sufficient conditions before observing prices.|
|Does swapping bills for reserves change inflation?|**No direct household credit in a bank sale.** Equal decision-relevant conditions imply identical price paths. Neither the direction nor the size of the US effect is identified by that accounting fact.|

Currency, reserves and deposits are claims held by different people. The US monetary base includes currency outside Treasury and the Fed, including bank vaults, plus reserve balances. Public currency excludes vaults. Bank deposits are bank debts. US M2 also includes qualifying time deposits and retail money fund balances. Treasury bills are separate. A loan creates an asset and a liability. A flow of spending can use the same stock repeatedly. [Measurement rules and alternate interpretations](translation-ledger.md) follow Fed H.6, BLS and BEA [U and I](sources.md).

A relative price can rise while an aggregate falls. Take two prices changing from (2,2) to (4,1). The old basket (3,1) now costs 13 instead of 8. The new basket (1,3) costs 7 at the new prices and 8 at the old prices. Laspeyres rises to 13/8 and Paasche falls to 7/8 of base. These illustrative baskets need no utility assumption. CPI-U emphasizes urban consumers' purchases, PCE uses a different chain formula and includes more spending on consumers' behalf, and the GDP deflator covers domestic production. Imported consumption and exports therefore enter differently. A gain on an existing security is not current consumption. As 001 and 002 suggest, desired units, available offers and actual purchases must also be kept separate. An aggregate introduces changing baskets and weights in addition to market adjustment.

## From the auction to the grocery bill

Assume par pricing, no coupons, zero reserve remuneration, working payment rails and a willing pooled bank with free intraday Fed credit. A $100 transfer illustrates the [014 result](../014-zero-rate-treasury-bills/investigation.md).

1. The bank borrows 100 reserves. Its matching debt to the Fed leaves equity unchanged.
2. The bank pays 100 for a new Treasury bill. Reserves fall and Treasury's Fed account rises. The bill is due in 13 weeks.
3. Treasury pays the recipient. Treasury cash falls, reserves return to the bank and the recipient gets a 100 deposit. **This is when the recipient can place an order.**
4. The bank repays the bridge loan. It now holds the bill against the deposit.
5. In the alternative path the Fed buys the bill at par. The Fed gains a security and credits 100 reserves. The bank has changed assets. The recipient's deposit, income and contractual rights are unchanged. Treasury gets no second payment. The bank can now settle with reserves immediately but has lost the bill's collateral services. A reason for someone to spend more still has to be shown.

If the seller is a **household**, the Fed credits its bank, the bank owes the seller a new deposit, and the seller gives up the bill. Buying power in a checking account rises. Financial wealth at par does not. If the bill could already have been sold immediately at par, the difference in feasible purchases can be small. Counting both household bills and deposits makes this a pure reallocation in that combined measure.

### What happens when the bill matures?

At date t let p be other payments, c available cash after taxes, m the face issued 13 weeks earlier (zero before week 13), r Fed-held principal exchanged for a new bill. Let d be primary placement capacity, h potential private retention and f same-day Fed take-up. All are jointly feasible nonnegative whole dollars. A sale x must fit d and split between h and f. Treasury needs p+m≤c+r+x. Hence a plan exists exactly when

```
r ≤ m   and   p + m ≤ c + r + min(d, h + f).
```

Choose x equal to the positive shortfall and retain min(x,h). This proves sufficiency as well as necessity. With r=m and h=0 the new gap must fit both d and f. A Fed exchange rolls principal. It supplies no additional purchasing budget. With no taxes, cash or exchange, the rule x=p+m, including each new maturity once, closes Treasury at zero every week. The bridge can be repaid from that week's payments plus redemption. This construction assumes placement and repayment capacity. An overnight quote alone guarantees neither.

In a [41-week paired replay](data/rollover.csv) both paths start with 80 bank reserves, 280 deposits, equal private wealth and no new-program bills. Each week collect 2, pay 6 and refinance all maturing face. Retention requires gross placement of 4, 8, 12 and 16 at weeks 0, 13, 26 and 39. With full Fed exchange, each week only 4 needs fresh placement and resale. Taxes, bridge, auction, rollover, redemption, payment, bridge retirement and resale are ordered. After week 39 both have 440 deposits. One bank holds 160 bills and 80 reserves, the other 240 reserves. Treasury cash is zero in both.

This is a counterfactual regime. Ordinary US bill auctions and Treasury cash, Fed secondary purchases under §14, reinvestment of the Fed's own maturities and collateralized bank facilities are distinct arrangements. The nonbank sale abstracts from dealers. Automatic unlimited free bank credit, guaranteed par take-up, an enduring zero peg and an unrestricted Treasury overdraft are not ordinary entitlements. No Treasury overdraft is used here. [Institutional sources](sources.md) and [proof checks](verification/logs/prior.log).

Consolidating Treasury and the Fed cancels the Treasury account and Fed-held bills. Privately held bills and reserves remain. Consolidating private sectors cancels deposits and loans between them. That operation hides the household budget and bank funding constraint needed to predict behavior.

### When are price paths the same?

Suppose the two portfolios enter decisions only as reserves plus par bills. Start with the same other state, including incomes, spending plans, technology and expectations. For each date use the same state transition, shocks and price selection. Moving x≤b from bills b to reserves r preserves r+b. Induction gives the same state and price at each date. This is a **sufficient** restriction, formally checked for a general state with integer observations. Different states could also happen to yield equal prices. At the outcome level, given positive matched spending E and real volume Y, equality at every date is equivalent to EᴬYᴮ=EᴮYᴬ at every date.

For a counterexample, eight units sell against $8 of orders. Suppose only immediately available reserves can settle an additional $4 loan-financed purchase before the cutoff. With $4 in bills the order fails, with $4 reserves it clears. Competitive bidding gives $1 versus $1.50. Reverse eligibility by requiring the bill as collateral and the ranking reverses. These assumptions should be tested. [Channel comparisons](audits/mechanisms.md) vary collateral, liquidity, interest income, credit policy and portfolio preferences separately. Equal administered rates alone leave these channels open.

## A small economy that actually trades

The [experiment](website/index.html) isolates the decision to make an extra payment using pre-existing Treasury cash. Its opening book differs from the refinancing example. All cases below start from this same dollar balance sheet. All opening bills are newly outstanding with 13 weeks left. The experiment lasts eight weeks. No currency, other assets, interest or foreign sector. Prices start at $1, inventories initially zero unless selected.

|Sector|Assets|Liabilities|Net worth|
|---|---|---|---:|
|Treasury|200 Fed cash|920 bills|−720|
|Fed|280 bills|200 Treasury cash, 80 reserves|0|
|Bank|80 reserves, 160 bills, 80 loans|280 deposits|40|
|Household A|120 deposits, 160 bills|40 loan|240|
|Household B|120 deposits, 160 bills|40 loan|240|
|Firm|40 deposits, 160 bills|0|200|

Each week the firm pays each household 4. Each pays 1 tax and receives 1 rebate through Treasury and bank accounts. Mature two-week loans are repaid. The selected intervention occurs. Households bid 4 each plus a chosen fraction of new eligible receipts. They can retain the remainder, repay old debt or buy an existing bill from the firm. The firm does not immediately respend the proceeds. Treasury can instead order 4 directly and pays only for filled orders. Every order must fit the payer's available balance.

Available units S equal inventory plus capacity, normally eight plus any spare units. A disruption removes two. Total bids B demand B/p units at quote p. If that exceeds S, the seller can raise its quote to B/S to avoid turning buyers away. It otherwise retains the old quote under downward rigidity, or resets each week to max(1,B/S) with a $1 floor. A fixed contract instead rations at $1. Sales are min(S,B/p). Allocate scarce goods in proportion to bids, leave unused funds with buyers, use inventories first and produce the rest. The firm pays fixed weekly wages even with idle capacity. These rules choose an adjustment mechanism, without assuming money directly sets inflation.

**First week, no spare units, full spending, price allowed to rise.** Base here equals reserves. Net claims exclude physical inventory.

|Operation|Base|Deposits|Private net financial claims|Goods spending|Production|Price|
|---|---:|---:|---:|---:|---:|---:|
|Unchanged|80|280|720|8|8|1|
|Fed buys bank bill|84|280|720|8|8|1|
|Fed buys household bill|84|284|720|12|8|1.50|
|Additional transfer|84|284|724|12|8|1.50|
|Treasury purchase|84|284|724|12|8|1.50|
|New bank loan|80|284|720|12|8|1.50|
|Lost capacity|80|280|720|8|6|4/3|

An extra transfer debits Treasury, credits reserves and adds a deposit. If the household retains all 4, or buys the firm's old bill, deposits still total 284 while goods spending stays 8. If it pays back 4 of old principal, loans and deposits both fall by 4 relative to the immediate credit. The government purchase places an order directly. A new loan adds 4 to both loan principal and deposits. Spending moves that deposit to the firm. Repayment in week 3 cancels principal and a deposit, returning deposits to 280. Default would have different entries.

With four spare units the same fully spent transfer produces 12 units at $1. With four goods already on hand it delivers 12 but produces only eight. A fixed quote and no spare units leave $4 of bids unfilled. With the upward-only rule the one-off transfer raises the price to $1.50. Subsequent $8 bids buy fewer units at that price and inflation returns to zero. Even repeating the $4 transfer weekly leaves total bids at $12 under this use-of-new-receipts rule. Deposits grow every week while inflation stops. These examples test alternatives to simply assuming a fixed price. [Journal](data/journal.csv) and [accounting conventions](audits/mechanisms.md).

## Mathematically defensible formulation

Fisher's exchange account sums monetary trades and separately counts currency and checks, MV+M′V′=Σpᵢqᵢ. An intermediate good can trade and the finished product can sell again. National accounts remove intermediate duplication and include such items as inventory investment and imputed services. The modern income version changes the object. Define E as nominal expenditure for the matching domain per period, M a positive mean stock, V=E/M turns per period and P=E/Y for a matched real volume Y>0. For GDP divide a 100-based deflator by 100. For the shop use deliveries when analyzing sales, and account separately for inventory changes when analyzing production.

With retrospective V, MV=PY holds by construction. Any positive path for M,P,Y permits V=PY/M. No arrow of causation follows. For two positive dates write Gₓ=X₁/X₀. Dividing the identities gives

$$
G_P=G_M G_V/G_Y, \qquad
P_1 \gtreqless P_0 \iff M_1 V_1 Y_0 \gtreqless M_0 V_0 Y_1.
$$

The comparison stands separately for greater, equal and less. Exact proportionality Gₚ=Gₘ holds **iff** Gᵥ=Gᵧ. With fixed Y, velocity can offset money growth completely. With fixed V, output growing at least as fast prevents a rise. If both vary the product test decides. With simple growth g, exact price growth is (gₘ+gᵥ+gₘgᵥ−gᵧ)/(1+gᵧ). Dropping the product and denominator adjustment gives only a small-change approximation. Log changes add exactly. Zero M makes retrospective V undefined. Zero Y prevents recovery of an implicit price. Zero initial price makes price growth undefined. Positive posted quotes without transactions need a separate measurement rule.

Over n periods let x̄ denote average log growth of X. Telescoping gives

$$
\bar p_n=\bar m_n-\bar y_n+\frac{\ln V_n-\ln V_0}{n}.
$$

If 0<L≤Vₜ≤U<∞, the absolute final term is at most ln(U/L)/n. More generally sublinear cumulative log velocity change is necessary and sufficient for the average gap to vanish. If excess growth tends in average to d, then average inflation tends to d under this condition. A positive lower limit suffices for positive lower-limit average inflation. With nonnegative long-run output growth this requires positive average money growth. Neither inflation every period nor convergence of annual inflation follows. For example alternating log inflation of 3 and −1 percentage points has positive mean. Convergence of the three period growth rates would suffice for rate convergence. Zero velocity trend is unnecessary for a particular positive sign. If velocity trends upward, even fixed balances can support rising spending. If it collapses, even expanding balances can lie idle.

### Causation and counterexamples

Specify buyer behavior before observing prices. Let a household sector bid a fraction s of its balances M on K divisible perishable goods, sellers auction all units, and receipts return as factor income after sale. With 0<s≤1 and K>0, sM/p=K uniquely clears at p=sM/K. A credible extra injection before bidding, without offset, raises prices proportionately at unchanged s and K. More generally, compared with an unchanged starting point, intervention A gives a higher price than B iff sᴬMᴬKᴮ>sᴮMᴮKᴬ. For a higher **rate** over a later interval the relative price Pᴬ/Pᴮ must rise over that interval. A higher level alone does not suffice.

With s=1/2, M=20 and K=10 the price starts at 1. Sustained 10% growth of M alone yields 10% inflation each period. Equal capacity growth leaves prices flat and faster capacity growth lowers them. Shrinking capacity by a factor 1/1.1 each period yields 10% inflation with unchanged money, but eventually implies near-zero output. A faster-turnover example instead reuses the same dollar in twice as many settlement rounds each period. Both show the cost of dropping long-run bounds. A one-time supply cut to eight raises price to 1.25 before an accommodated loan to restore a desired cash buffer.

Two economies can look identical forever. Let u=10+t and K=10. In one, policy supplies 2u and people bid half. In another, planned spending u induces accommodation to 2u and people bid the lesser of u and their balances. Both show M=2u, P=u/10, Y=10 and V=1/2. Double available balances unexpectedly with u unchanged. Bids double only in the first. The second permits a permanent level increase with no eventual price effect. A money-demand relation Mᵈ=kPY would likewise require market clearing and independent restrictions on k and Y. Estimating k from the same outcomes supplies neither. [Mechanism audit](audits/mechanisms.md) includes comparisons where the intervention prevents deflation or reduces an observed price rise.

## Empirical status

Use annual means of US data through 2024. In ordinary percentage changes, 2009 M2 rose **8.06%** and CPI fell **0.32%**, while the GDP deflator rose **0.61%**. In 2023 M2 fell **3.42%** while CPI rose **4.13%**. These are direct counterobservations to two same-year M2/CPI sign claims. In 2020 M2 rose 19.06%, with consumer inflation of 1.25%. CPI growth rose to 7.99% in 2022 and then slowed. Revised-data one-year CPI forecasts adding M2 growth improved overall in 1990–2024, barely improved through 2019 and worsened in 2007–13. Money demand, fiscal transfers, credit use, production disruptions, energy and policy responding to expected conditions all complicate inference.

Across WDI economies in 1960–2024, 39 spells met the preselected threshold of at least 25% consumer inflation in every year for at least five years. Of 23 with complete money and output data, 22 had positive mean broad money growth above real GDP growth, including all 11 complete decade-long spells. Ecuador 1997–2001 is the exception and spans a currency crisis and dollarization. All 56 complete sustained rapid money-growth spells had positive average CPI inflation, only 31 as high as 25% geometrically. This supports a strong association with persistence and scale. It cannot settle which variable led, and missing cases matter.

Fisher's normal proportionality uses restrictions on deposits, trade and turnover. Friedman distinguishes stable demand for money from constant velocity and allows variable lags. Keynes allows demand to raise output or run into bottlenecks. Loan creation, conflict over wages and markups and monetary accommodation can describe successive stages. Mosler's near-equivalence claim is strongest with matched services and yields. His issuer-price argument can anchor an offer without fixing the entire private price index. Bank-level research using different regulatory costs of reserves suggests a lending channel. Narrative monetary shocks give evidence for delayed effects of unexpected interest-rate decisions. Neither intervention duplicates the bill experiment. [Original sources](sources.md), [rival predictions](audits/mechanisms.md) and [empirical audit](audits/empirical.md) give the evidence and uncertainties.

## Verification status

Lean 4.31.0 verified [12 results](verification/lean/Money.lean) on positive whole-unit observations, explicit infinite sequences and common transitions. [Axiom reports](verification/logs/lean.log) contain only standard foundations. Real-valued algebra, limits and causal interpretations are written arguments. The [replay](verification/logs/replay.log) rechecks the 32 earlier proofs, 117,649 factor combinations, exact journals, empirical tables, and an independent browser model on 2,088 paths. No machine proof of real-world behavior or causal identification is claimed.

## Economic and causal significance

Payment capacity and purchasing power answer different questions. Changing financial composition can relax a constraint even without creating private financial wealth. Creating a deposit may finance goods, refinance a liability, or leave orders unchanged. A monetary cause must be specified as an operation whose effect survives comparison with an otherwise comparable path.

## What we now know

Within the matched domain the sign test is exact. Under a stable long-run turnover trend of zero, persistent average inflation and excess average money growth coincide asymptotically. Specified spending and production decisions can turn the relationship into a causal result. Neither instantaneous necessity nor sufficiency survives without restrictions.

## What we still do not know

Which monetary definition best predicts spending across regimes, how fast desired ownership adjusts, and whether reserve substitution matters at permanent zero rates remain unresolved. The strongest objection to interpreting long-run co-movement causally is that prices, credit demand and policy can generate the very money growth used to explain them.

## Dependencies and recommended subsequent investigations

[001, 002, 011, 012, 014 and upstream review](audits/repository.md). Q-014-3 gains a conditional result. No earlier entry is overwritten. The most valuable observation would be plausibly exogenous bank exposure to bill replacement at matched yields, linked through loan approvals and borrower expenditures to actual quantities and seller prices. [Research designs](unresolved-questions.md).

## Research limitations

The one-good mechanisms demonstrate possibility. No empirical prevalence is assigned to them. The evidence uses revised aggregates, uneven coverage and selected models of identification. No estimate of the permanent US regime, external audit or complete legal feasibility analysis was obtained. [Adversarial review](audits/review.md).
