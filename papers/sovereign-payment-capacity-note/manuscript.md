# When Does a Treasury Need a Buyer?

*Payment deadlines, central bank credit and the 2011 US crisis warning*

**Abstract.** Can the loss of buyers for government securities, by itself, prevent a treasury from paying in its own currency? We characterize the least cumulative credit needed to meet a finite schedule of payments. A sale is decisive exactly when the credit available covers the largest cash gap with the sale but falls short of the largest gap without it. The test includes the payments created by the sale. A short-term security can therefore cover an early gap while making a later one worse. We verify the result in Lean and apply a one-day stress test to 241 US Treasury reporting dates in 2011. Removing all cash issue receipts, with other entries fixed, produces 56 negative simulated closes. Removing a tenth produces none. These counts measure exposure under a fixed payment calendar. They cannot establish the high probability of crisis suggested by Mitt Romney’s December 2011 warning.

**Keywords**   Sovereign liquidity, Treasury securities, debt maturity, formal verification

**JEL**   E42, E58, H63

## 1. The claim at issue

On December 15, 2011, the US Treasury began the day with $25.651 billion in its Federal Reserve account. It paid out $161.847 billion and closed with $106.625 billion. On the same day it recorded $192.882 billion in cash receipts from debt issues. Could it have made the payments had those receipts failed to arrive? The figures tell us how much cash would have been missing by the close. They leave open who could have supplied it and when.[^dts]

On December 19, 2011, Mitt Romney told Bill O’Reilly that, if Barack Obama won reelection, there was a “very high risk” that the United States would hit a “Greece-like wall” and face a financial crisis like Greece’s or Italy’s before the end of Obama’s second term. On November 4, 2011, he had argued that “if we stay on the present course, we will face tomorrow what Greece, Italy, and Spain face today. But there is no nation big enough to bail us out.” On May 17, 2012, in recorded remarks at a Boca Raton fundraiser published by *Mother Jones*, Romney explicitly spelled out the currency-user mechanism behind that warning: “as soon as the Fed stops buying all the debt that we’re issuing… we’re going to have a failed Treasury auction, interest rates are going to have to go up… The Chinese aren’t loaning us anymore. The Russians aren’t loaning it to us anymore. So who’s giving us the trillion? And the answer is we’re just making it up.”[^rom]

This comparison treated the United States as a currency user facing the same rollover wall as Greece. We test the core mechanism: when does losing private bond buyers actually prevent a government from paying bills in its own currency, and what protected U.S. Treasury financing under 2011 law? We take reelection as a condition of the forecast and make no estimate of its causal effect.

## 2. Payment capacity and monetary authority

Cole and Kehoe study when a loss of confidence can generate an equilibrium debt crisis and how maturity changes that risk.[^cole] De Grauwe contrasts a state that can call on its central bank with a member of a monetary union. His appendix also allows a government that could pay to prefer a haircut.[^grauwe] Tymoigne and Wray emphasize the scope for a sovereign to issue its own unit and the possibility of changing restrictions on that power.[^wray]

We take the payment decision as given and ask whether the treasury can execute it under the arrangements available at each deadline. To see why that qualification matters, suppose a supplier is owed 100 and the treasury has 20. A central bank can create 80 in reserves for a commercial bank. That transaction alone leaves treasury cash at 20. Under a different rule the central bank can advance 80 directly to the treasury. The treasury can then pay 100. The recipient bank gains 100 in reserves and credits the supplier’s deposit by 100. The treasury still owes the central bank 80.

The two operations use the same unit of account. Their effects differ because they credit different accounts. Consolidating the public institutions eliminates the reciprocal claim after the advance, but cannot tell us whether the treasury could obtain it. Selling a security is yet another operation. A new sale can credit the treasury. A resale between two investors leaves the issuer’s cash and promised fixed payments unchanged.

Our contribution is a test that specifies when those distinctions change a payment outcome. Its mathematical basis is familiar. A cash balance kept nonnegative by the smallest possible additions is a discrete instance of one-sided reflection.[^kruk] A closely related maximum cumulative deficit appears in the measurement of banks’ intraday liquidity use.[^basel] We apply that result to paired sovereign payment schedules and make the change in contractual obligations explicit. We make no claim to priority for the mathematics, the economic argument or its formal verification.

There is no claim here that a treasury should always use the facility. Choosing a financing policy would require a model of its effects on prices, output and the distribution of risk. The narrower question is whether losing a sale rules out every way of paying the specified bills within a given set of available transactions.

## 3. The minimum credit requirement

Consider a government with obligations payable in its own floating currency. Order the payment events from 1 to *n*. At event *t*, the treasury receives usable funds *rₜ* before paying *bₜ*. Its initial balance is *c*. All three are nonnegative integers in a fixed monetary unit. Split a day into separate events if a payment precedes a receipt. Cash carries forward without loss. A single account serves all claims. Instructions are authorized, transfers clear at once and no creditor requires conversion into another asset.

The treasury can draw any nonnegative integer amount up to a cumulative limit *K*. Advances are immediately spendable and carry no interest or repayment within the horizon. Subsequent receipts do not replenish the facility. Any separately scheduled service on past advances belongs in the payment stream. This convention makes *K* a limit on total advances, distinct from the maximum outstanding balance on a revolving line.

At each deadline *k*, track the gap before new advances and its running maximum floored at zero. Set *G₀* = −*c*. Update the gap after each event.

$$ Gₖ = Gₖ₋₁ + bₖ − rₖ,       Lₖ = max {0, G₀, …, Gₖ}.   (1) $$

**Proposition 1.** A payment plan exists through event *n* if and only if *K* ≥ *Lₙ*. One rule attains the minimum at every deadline using only information available by that deadline.

*Proof.* Let *Dₖ* denote cumulative advances by event *k*. After payment the balance is *Dₖ* − *Gₖ*. Every successful plan must satisfy *Dₖ* ≥ *Gₖ*. Advances are nonnegative, so *Dₙ* must cover the largest of those gaps and zero. Conversely, set *Dₖ* = *Lₖ*. The increase from one event to the next is nonnegative and never takes total advances beyond *Lₙ*. The resulting balance *Lₖ* − *Gₖ* is nonnegative at every event. Applying the same argument to each shorter horizon establishes minimality at every deadline. ∎

Equivalently, with *x* units left from the preceding event, draw exactly max{0, *bₜ* − *x* − *rₜ*}. No forecast of future receipts is needed. Replacing the cap by unrestricted timely access guarantees that every finite sequence can be paid, even if no securities are sold. This corollary derives its force from the assumed access. The ability to create reserves alone gives no assurance that the treasury can draw on them.

**Feedback.** The unrestricted result allows the next bill to rise after today’s advance or a buyer to withdraw in response. At each step the rule covers any finite amount then due. This reasoning requires a well-defined sequence. It does not solve a simultaneous pricing problem in which the amount due depends on the very advance needed to pay it.

**Timing.** Consider two treasuries that open with zero, must pay 100 and receive 100 that day. The first receives the transfer before the payment and needs no advance. The second receives it an hour later and needs 100. Aggregating the events into a single daily net flow makes the two cases indistinguishable. The final shortfall is always a lower bound on the credit required.

## 4. When one sale changes the outcome

Compare two schedules with the same opening cash, other receipts, inherited obligations and credit limit. The sale schedule adds cash proceeds and all resulting contractual payments within the horizon. The alternative omits both. Let *Lˢ* and *Lᴺ* denote the full-horizon minima with and without that sale, respectively.

**Proposition 2.** Removing a sale makes a previously feasible schedule infeasible exactly when

$$ Lˢ ≤ K < Lᴺ.   (2) $$

*Proof.* Apply Proposition 1 to each schedule under the same limit. The first inequality permits every payment with the sale. The strict second inequality rules out every plan without it. The two statements are jointly necessary and sufficient. ∎

To see the role of maturity, consider a security that delivers *q* at issue and requires a single payment *q* + *i* at maturity, with *i* ≥ 0. Divide the original gaps into three groups. Let *A* be the maximum before issue, *M* the maximum while the proceeds are available and *Z* the maximum from redemption onward. These are signed maxima. Omit any empty group. Before issue nothing changes. While the security is outstanding, each gap falls by *q*. After redemption each rises by *i*. Hence

$$ Lᴺ = max {0, A, M, Z},       Lˢ = max {0, A, M − q, Z + i}.   (3) $$

For three nonempty groups, substitution in (2) gives *A* ≤ *K*,   *K* < *M* ≤ *K* + *q*,   and *Z* + *i* ≤ *K*. A buyer is decisive only if the otherwise unpayable obligations fall in the window covered by the security. The treasury must also be able to service the new claim. For a coupon security, apply (1) to each coupon and redemption separately.

**Example.** Begin with no cash. A security brings in 60 at the first event and costs 65 at the third. An inherited payment of 80 falls due at the second. If a tax receipt of 80 arrives before redemption, the required facility falls from 80 to 20. If the receipt never arrives, issuing the security raises the requirement from 80 to 85. Table 1 gives the arithmetic.

**Table 1. Cumulative gaps before advances, in monetary units**

|Receipt at event 3|Sale|Event 1|Event 2|Event 3|Minimum|
|---|---|---:|---:|---:|---:|
|80|No|0|80|0|80|
|80|Yes|−60|20|5|20|
|0|No|0|80|80|80|
|0|Yes|−60|20|85|85|

*Note.* Each pair holds the tax receipt fixed. A negative gap is a cash surplus. The last column is the largest positive gap across the row.

In the second pair the treasury could decline to issue the security. An additional option cannot shrink the set of feasible plans. The adverse comparison concerns a commitment to a particular contract. At zero interest the original gap returns at maturity and this increase disappears.

## 5. A one-day test using US Treasury accounts

We examine all 241 reporting dates from January 3 through December 15, 2011. The sample starts with the first statement of the year and ends when the December 13 note auction settled. We join the Federal Reserve Account closing balance in Table I of the Daily Treasury Statement to the cash proceeds of public debt issues in Table II. We use the cash entry after the adjustments in Table III-B. Gross changes in outstanding face value would include transactions that never credit this account.[^data]

For each day separately, remove a fraction *α* of that day’s cash issue receipts *I* from the reported close *E*. Keep the opening balance, inherited redemptions, transfers and all other recorded flows fixed. We allow no replacement in this calculation. A lower bound on the credit needed to meet every deadline that day is

$$ H(α) = max {0, αI − E}.   (4) $$

A negative simulated close is an arithmetic shortfall if every recorded withdrawal must go ahead. A positive close cannot establish that all the earlier deadlines could have been met. With nonnegative receipts and withdrawals, the largest gap lies between *H* and total withdrawals less opening cash, floored at zero. Receiving all remaining funds first attains the lower bound. Paying all bills first attains the upper bound. These orderings bound the information in the totals. A particular payment system can rule out either ordering.

**Table 2. Removing a share of cash issue receipts on each of 241 days**

|Share removed|Negative closes|Median gap, $bn|Largest gap, $bn|
|---:|---:|---:|---:|
|10%|0|n.a.|0.00|
|25%|9|5.95|13.61|
|50%|28|20.69|41.89|
|75%|44|36.86|72.66|
|100%|56|56.84|110.10|

*Note.* The median covers positive gaps only. Each experiment starts from that day’s recorded opening cash. Values are rounded after calculation. Source data are in millions of dollars.

At full removal the largest gap occurred on March 31. Cash issues of $221.299 billion exceeded closing cash of $111.203 billion by $110.096 billion.[^march] Of the 56 negative closes, 44 fell on Thursdays. That concentration cautions against treating dates as independent trials. No observation changes sign under nearest-million rounding of the two inputs.

The category spans instruments and purchasers. We cannot isolate a withdrawal by one country. Adding daily gaps would ignore how earlier decisions alter later balances, coupons and maturities.

## 6. One settlement day in detail

December 15 illustrates the difference between the loss of a buyer and the disappearance of an entire category of receipts. Subtracting the $192.882 billion entry from the $106.625 billion closing balance implies $86.257 billion of missing cash. The opening balance plus $242.822 billion of deposits less $161.847 billion of withdrawals reproduces the published close within $1 million, consistent with rounding. The upper bound from the ordering of transactions is $136.196 billion. We cannot recover the actual intraday maximum from these totals.

The day also included settlement of a reopened Treasury note. At the December 13 auction, Treasury received $74.207 billion in tenders and accepted $21.000 billion in face value excluding the Federal Reserve SOMA allotment ($768.6 million, rolled over noncompetitively). Primary dealers alone tendered $46.192 billion—more than 2.2 times the public offering—consistent with the New York Fed’s primary-dealer expectation of pro-rata bidding in every auction. Its high yield was 2.020%. The published price and accrued interest imply settlement of approximately $20.997 billion for that subtotal. Deducting this amount alone leaves about $85.628 billion at the close.[^auction]

This subtraction holds offsetting entries fixed. Even the loss of the whole auction subtotal would leave cash at the close. The day’s total receipts from new issues were more than nine times as large.

In the unrestricted counterfactual, no new securities need be offered and reserve balances can earn zero. The government still honors outstanding coupons and principal. A missing receipt can increase the required advance. The payment rule changes the mix of public liabilities without requiring a buyer.

## 7. What the comparison with Europe can establish

In 2011 the institutional question was whether the necessary dollars would reach the Treasury’s account. The Federal Reserve’s authority to purchase government securities on the open market did not give Treasury an automatic right to an unlimited advance. The temporary authority for direct purchases had expired in 1981.[^law] In the euro area, Article 123 restricted central bank credit to governments and direct purchases of their debt. Neither Greece nor Italy could unilaterally order the Eurosystem to credit its treasury.[^euro]

On December 5 the IMF approved another conditional disbursement to Greece. Italy had just sold ten-year securities at a yield of 7.56%.[^events] Italy’s sale illustrates how the cost of new debt can rise even when the issuer can still place it.

The strongest case for treating daily cash flows as exposed under fixed standing cash rules is that a total loss of receipts could matter quickly: even a $50 billion facility available in full at the start of each separate experiment would have left 32 of the 241 daily gaps uncovered at full removal (an illustrative cap checked in `check.py`). Yet that hypothetical strips away the U.S. currency-issuer machinery that actually operated in 2011: unlimited Federal Reserve secondary-market open-market purchase authority under Federal Reserve Act §14(b), SOMA rollovers, 21 primary dealers expected to bid in every auction backed by Fed liquidity, and unilateral Congressional authority to amend self-imposed statutes without any external treaty veto.

Moving from exposure to a high probability of crisis would require evidence that buyers were likely to withdraw at the relevant scale, that no timely substitute would be available, and that the resulting shortfall would produce the specified event before the deadline. The December auction provides evidence of demand at the terms offered. It cannot rule out a future change in expectations. Neither the equilibrium analogy nor the cash data establish those joint probabilities.

**Retrospective comparison.** Obama won reelection. The ten-year Treasury par yield reached a maximum of 3.04% on December 31, 2013, across 1,000 observations from January 20, 2013 through January 19, 2017.[^history] The US series stayed below the Italian auction benchmark. Daily par yields differ from auction yields. This comparison addresses only the cost of issuing debt. It cannot detect a missed payment or establish whether a rescue was needed. One realized path cannot establish the probability as of December 2011.

## 8. Verification and conclusion

Lean 4.31.0 checks the unrestricted payment recursion, the existence and minimality of cumulative advances, and the interval in (2). The proof links the increments of the running maximum to the original rule of crediting the current shortfall. It also verifies the three timing regions for a single payment at maturity, including a maturity beyond the observation window. A separate Python program compares direct simulation with the inequalities in 108,000 small integer cases. The program reproduces the tables from saved inputs. Neither the institutional assumptions nor the interpretation of Treasury records has been certified by Lean.

With unrestricted timely access to the payment currency, the loss of security buyers alone cannot force a nominal payment failure. The theorem leaves open whether recipients would try to exchange their balances for goods or foreign currency, and at what prices. With limited access, a buyer can be indispensable for a particular deadline. Which of these descriptions applies depends on the actual route by which the treasury obtains spendable balances. The evidence examined here supports exposure to missing receipts under fixed arrangements. It provides insufficient grounds for the reported degree of confidence in a Greece-like or Italy-like US crisis.

**Replication materials.** The accompanying archive contains the Lean source and version pin, a theorem guide, Treasury extracts, source queries, verification logs and an offline replay script. All examples and cash calculations use public data or explicitly constructed schedules.

[^dts]: US Department of the Treasury, [*Daily Treasury Statement, December 15, 2011*](https://fiscaldata.treasury.gov/static-data/published-reports/dts/DailyTreasuryStatement_20111215.pdf), tables I, II and III-B. We use the Federal Reserve Account and exclude separate tax and loan balances.

[^rom]: Justin Sink, [“Romney: US Could Face ‘Financial Crisis’ Like Greece, Italy If Obama Is Reelected,”](https://moslereconomics.com/2011/12/21/romney-us-could-face-financial-crisis-like-greece-italy-if-obama-is-reelected/) December 20, 2011, excerpt reproduced by Warren Mosler, December 21. Frances Martel, [“Bill O’Reilly Grills Mitt Romney on His ‘Massachusetts’ Conservatism,”](https://www.mediaite.com/media/tv/bill-oreilly-grills-mitt-romney-on-his-massachusetts-conservatism/) *Mediaite*, December 19, 2011, confirms the interview date. Mitt Romney, [“Remarks at the Americans for Prosperity Conference,”](https://www.presidency.ucsb.edu/documents/remarks-the-americans-for-prosperity-conference-washington-dc) Washington, DC, November 4, 2011, American Presidency Project. Mitt Romney, [“Full Transcript of the Mitt Romney Secret Video,”](https://www.motherjones.com/politics/2012/09/full-transcript-mitt-romney-secret-video/) Boca Raton, FL, May 17, 2012, published by *Mother Jones*, September 2012.

[^cole]: Harold L. Cole and Timothy J. Kehoe, [“Self-Fulfilling Debt Crises,”](https://doi.org/10.1111/1467-937X.00123) *Review of Economic Studies* 67, no. 1 (2000), 91–116. See also the authors’ [staff report abstract](https://www.minneapolisfed.org/research/staff-reports/selffulfilling-debt-crises).

[^grauwe]: Paul De Grauwe, [*The Governance of a Fragile Eurozone*](https://cdn.ceps.eu/wp-content/uploads/2011/05/WD%20346%20De%20Grauwe%20on%20Eurozone%20Governance.pdf), CEPS Working Document 346, May 2011, 2–5 and appendix I, 22–25.

[^wray]: Éric Tymoigne and L. Randall Wray, [*Modern Money Theory 101: A Reply to Critics*](https://www.levyinstitute.org/wp-content/uploads/2024/02/wp_778.pdf), Levy Economics Institute Working Paper 778, November 2013, introduction and note 1. This later treatment supplies conceptual context only.

[^kruk]: Łukasz Kruk, John Lehoczky, Kavita Ramanan and Steven Shreve, [“An Explicit Formula for the Skorokhod Map on [0,a],”](https://doi.org/10.1214/009117906000000890) *Annals of Probability* 35, no. 5 (2007), 1740–68, eq. (1.1) and following discussion.

[^basel]: Basel Committee on Banking Supervision, [“Liquidity Monitoring Metrics,”](https://www.bis.org/committees/bcbs/basel-framework/standard/srp/50/inforce/2019-12-15/published/2019-12-15) *Basel Framework*, SRP50.64. The bank metric measures flows. Our test also deducts opening cash.

[^data]: US Department of the Treasury, [*Daily Treasury Statement*](https://fiscaldata.treasury.gov/datasets/daily-treasury-statement/), Fiscal Data, tables I and II, January 3 to December 15, 2011. The archived series may incorporate revisions. We use it to reconstruct exposure, without assuming that the computed statistics were published in 2011.

[^march]: US Department of the Treasury, [*Daily Treasury Statement, March 31, 2011*](https://fiscaldata.treasury.gov/static-data/published-reports/dts/DailyTreasuryStatement_20110331.pdf), tables I and III-B.

[^auction]: US Department of the Treasury, [“Treasury Auction Results,”](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2012/R_20111213_3.pdf) December 13, 2011, CUSIP 912828RR3. Multiply $21,000,057,400 by the sum of 99.819684 per $100 and $1.64835 per $1,000, each converted to a fraction of face value. Maturity was November 15, 2021.

[^law]: Federal Reserve System Study Group, [*Alternative Instruments for Open Market and Discount Window Operations*](https://www.federalreserve.gov/monetarypolicy/files/fomc20021201memo01.pdf), December 2002, 1-21, note 17. See also [Federal Reserve Act, §14(b)](https://www.federalreserve.gov/aboutthefed/section14.htm). This describes ordinary operations and does not exhaust potential emergency legislation.

[^euro]: [Consolidated Treaty on the Functioning of the European Union](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12008E123), art. 123(1), 2008 OJ C 115. The prohibition on direct purchases is distinct from operations in the secondary market.

[^events]: International Monetary Fund, [“IMF Executive Board Completes Fifth Review Under Stand-By Arrangement for Greece and Approves €2.2 Billion Disbursement,”](https://www.imf.org/en/news/articles/2015/09/14/01/49/pr11440) press release 11/440, December 5, 2011. Guy Dinmore and Ruadhán Mac Cormaic, [“Italian Yields Hit Euro-Era Highs in €7.5bn Auction,”](https://www.irishtimes.com/business/markets/bonds/italian-yields-hit-euro-era-highs-in-7-5bn-auction-1.17898) *Irish Times*, November 30, 2011.

[^history]: US National Archives, [“2012 Electoral College Results.”](https://www.archives.gov/electoral-college/2012) US Department of the Treasury, [“Daily Treasury Par Yield Curve Rates,”](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2013) ten-year series, 2013–17. See the replication archive for all five annual requests.
