# Can a government that issues its own currency ever be financially unable to meet obligations denominated in that currency?

**Yes, if the test is access to spendable funds by the deadline under the rules in force.** The power to create money somewhere in the public sector can coexist with a binding shortage in the account that must pay. **No**, for a fixed domestic nominal payment, if the responsible authorities can lawfully create the shortfall, make it available to the payer and complete the required credit in time. The evidence reviewed establishes delays and restructuring. It does **not** establish a historical case in which every lawful, timely route for a fully cooperating national issuer was exhausted.

The supplier has delivered the order. The invoice is valid. Treasury has 20 and owes 100 tomorrow at noon. Imagine watching the balance at the supplier's bank. Which event would persuade you the debt has been paid? Now suppose no money arrives. Which records would tell you why?

[Try the seven experiments](website/index.html) · [Inspect the accounts](models/balance-sheets/journal.csv) · [Source register](sources.md)

## Original English proposition

The question in the title challenges a universal proposition. No government satisfying the stated issuer test can ever lack the financial means to discharge a qualifying obligation on time. One coherent instance can refute the universal in a model class. One documented historical instance would answer the historical existence question. These require different evidence.

## Semantic interpretation

Here a financial inability means there is **no lawful history that ends in timely discharge**, and putting adequate ordinary funds in the payer's account would restore such a history while keeping authority to spend, the contract and payment technology fixed. This diagnostic identifies a binding shortage. It permits a legal cause. A separate ban on spending or a broken transfer system might itself block every payment even after adding funds.

The core issuer is a national public system with its own unit and power to originate domestic settlement liabilities. The model gives its central bank the ability to issue any finite quantity of reserves against loans to banks. The model currency floats without a conversion promise. That test can be applied before seeing the bill. Whether a reserve creation operation credits Treasury is a further fact.

The obligation requires an irrevocably usable deposit of 100 at a domestic supplier's bank under domestic law by noon. No grace or substitute IOU. This convention makes the end of the transfer observable. Actual contracts differ.

| Actor | Regime | Claim | Available rules | Time | Verdict on inability | Decisive premise and evidence |
|---|---|---|---|---|---|---|
| Treasury alone | National float | Supplier | Cash 20, binding offers only, no new funds | Noon | Yes in model | No timely source, THM-012-A |
| All public actors | Same | Same | Unlimited bank reserves, fiscal draw forbidden | Noon | Yes, legal and financial | No onward route, blocked |
| All public actors | Same | Same | Uncapped fiscal line, two ticks needed | One tick left | Yes under timed test | Willing cooperation cannot accelerate availability, timing |
| All public actors | Same | Same | Gap draw permitted and timely | By noon | No | Transfer and final credit work, route |
| Legislature and operators | Same | Same | Can change access rule (capped advance, domestic vs external consent) | By noon | Depends | Enactment plus execution must fit and gap ≤ cap. `fewerVetoes`, `vetoMatters`, `notSufficient`, `notNecessary`, `capBinds`, `execute_iff_canPay` |
| Consolidated accounts alone | Same | Same | Decision rights omitted | Noon | Undetermined | Identical accounts, opposite outcomes, lostDecision |
| Payer under a definition excluding self-imposed constraints | National float | Fixed domestic amount | Frictionless fiscal issue and delivery | At maturity | No shortage of units | Exclusion changes domain. No proof of actual access, M1 |
| Treasury facing several creditors | Any | Two claims of 60 | 100 shared | Same noon | Yes jointly, no individually | Common resource limit, competing |
| Treasury facing uncertain consent | National float | Supplier | One of two channels responds | One prior choice | Possible yet not guaranteed | Information order, foresight |
| US Treasury | National dollar | Federal queue | Ordinary cash and borrowing rules, May 2023 | Projected June 5 | Credible conditional risk, unobserved | Cap, cash and response of Congress, U3–6 |
| US Treasury | National dollar | Book-entry bill | Participant redemption rules | July 11, 2023 | No demonstrated inability | U7–8, U11 and D2 give terms and aggregate redemption |
| UK Treasury | National sterling | Hypothetical bill | Existing and temporarily extended overdraft | April 2020 | Amount-specific access unresolved | Announcement and balances, K1–4 |
| Ghana | National cedi | Old domestic note | Statutory credit and emergency route | February 20, 2023 | Delay supported, exhaustion unresolved | G1–8 |
| Greek government | Euro member | IMF payment | Programme finance | June 30, 2015 | Arrears, outside domain | Union and SDR obligation, E1–5 |
| National issuer promising conversion | Peg or separate undertaking | Domestic amount plus redemption | Limited external assets | On demand | Possible failure of extra leg | Cannot create the other asset, CEX-012-F |
| Creditor evaluating real value | Any | Paid fixed sum | Prices may change | After payment | Real loss possible | Different test, CEX-012-H |

Foreign residence alone leaves the currency test intact. Foreign law can change remedies. An indexed amount needs fixing. A promise measured domestically but requiring foreign delivery lies outside the purely domestic result. A currency board can issue local notes but face a backing constraint. A monetary union member can have a national central bank without unilateral fiscal command over the common settlement asset.

## Verdict

1. **Mathematical possibility established.** Even willing public actors with a functioning system and unlimited nominal issue can fail the timed funding test. They cannot fail for lack of nominal funds under the constructive access and delivery conditions below.
2. **Institutional possibility supported within a specified process.** Under ordinary US federal cash management and borrowing rules in May 2023 a funding constraint could bind the full queue if usable cash, compatible financing and extraordinary headroom ran out before the next settlement. Treasury identified that prospect. For an individual prioritized invoice, or every legally arguable action of the wider sovereign, the available evidence cannot close the menu. UK and Ghana provisions further show that access can be conditional.
3. **Historical occurrence of the strongest claim unresolved.** Issuers have delayed payments. A missed payment rarely discloses all unchosen routes. Neither a default database nor a later rescue proves the counterfactual.

## Mathematically defensible formulation

Write B for cash, P for amount due, L for additional usable funding and m for what actually arrives. All are nonnegative integer units. If payment completes and there are no other flows, closing cash is B + m − P. That identity cannot itself produce m.

Suppose any amount through L can be obtained on time, surplus can remain, no unauthorized overdraft is allowed and the authorized transfer otherwise works. Then

**Payment is feasible exactly when P ≤ B + L.**

Any successful draw is bounded by L and must cover P with B. Conversely draw the positive part of P − B. That is the smallest sufficient amount. For 20 and 100, 80 works exactly. At 79 Treasury has 99 and still owes all 100 under the indivisible instruction. A ceiling that nobody will lend is not an attainable L.

For several sources replace L with the greatest **jointly attainable net proceeds** compatible with executing the payment. If no greatest value exists, require an actual plan covering the gap. Two lenders each prepared to take 60 cannot supply 120 against one shared issue limit of 60. A fee of one on an 80 loan leaves only 79. A receipt after noon can produce adequate closing cash despite a missed payment.

**Test the central inference without assuming success.** Begin with a valid open claim. The bank may borrow from the central bank at any size. This increases its reserves and matching borrowing. Treasury cash is unchanged. A separate fiscal draw may increase Treasury cash and its debt if permitted and its delay fits the remaining window. Settlement may debit sufficient cash, increase reserves, create a matching supplier deposit and close the claim. Histories may stop at any step.

In this closed model, success is equivalent to **B ≥ P or a permitted draw whose delay fits**. If the line works, draw the gap and settle. If it does not and B < P, every bank issue preserves the same inadequate cash and open claim. Induction rules out every combination. Fixing B at P instead enables immediate settlement, so the obstacle meets the financial diagnostic. Tax, asset sales, debt sales, unconditional transfers or a lawful overdraft can replace this facility in an expanded model. A negative proof must then exclude those routes too.

**Rule-change governance and external vetoes (Revision 2).** When a standing prohibition can be amended into a capped advance facility (`cap`) subject to unanimous consent from a list `required` of veto-holding actors within remaining slack `slack`, balanced ledger execution on `Capacity.Book` (`RuleChange.CanExecute`) is equivalent to `p ≤ b ∨ (Adopted required answer slack ∧ p ≤ b + cap)` (`RuleChange.execute_iff_canPay`), matching `Capacity.Feasible` with effective limit `0` before adoption and `cap` after timely adoption (`canPay_iff_feasible`). All four double-entry conservation equations of `Capacity.Balanced` hold along every reachable step (`cappedBooks`), and bank reserve issuance remains unconstrained (`cappedIssues`). Removing an external veto never removes payment capacity all else equal (`fewerVetoes`), and flips payment from impossible to possible *if and only if* `b < p`, `p ≤ b + cap`, all domestic actors consent by `slack`, and the outsider does not consent by `slack` (`vetoMatters`, witnessed non-vacuously by `vetoWitness` and `balancedVetoExecution`). Three limits are formally verified: domestic control is **not sufficient** (`notSufficient` — a late domestic legislature still misses the bill), **not necessary** (`notNecessary` — timely external consent still pays it), and a **statutory cap still binds** shortfalls above `cap` regardless of adoption speed (`capBinds`, illustrated historically by the 1942–1981 U.S. Federal Reserve Act §14(b) $5 billion direct-purchase authority). These theorems hold fixed political incentives, market reactions, real resources, and non-advance instruments such as Art. 128(2) TFEU coin-volume approval versus 31 U.S.C. §5111 domestic coinage authority; see [translation ledger](audits/translation-ledger.md) and [institutional audit](audits/institutional-audit.md).

With interchangeable cash, known usable receipts, unrestricted carry, no competing obligations and unlimited processing, checking cumulative resources against cumulative claims at every due time is necessary and sufficient. Pay in deadline order. Each prefix inequality ensures the next payment fits. This proof cannot assume new borrowing has no future service cost. A strategy under uncertainty must also use only information available when each decision is made.

## Verification status

[Lean 4.31.0](verification/lean/README.md) checked 30 declarations (14 in `Capacity.lean`, 4 in `Journal.lean`, 12 in `RuleChange.lean`), including the exact funding threshold, constructed path, issuer witness, invariant excluding payment, access timing, aggregation loss, journal algebra, quantifier counterexamples, rule-change monotonicity, exact external-veto characterization with non-vacuity witness, three governance limits, and the balanced double-entry execution bridge. Only standard foundational axioms appeared. [Replay](verification/logs/replay.log) includes 9,261 one-source triples, 36,864 candidate plans in 576 contexts, 6,912 admissible and 352 paid, and 2,024 numerical website comparisons. These are deterministic test counts. The seven experiments also passed browser checks at 390 and 1,230 pixels.

The general prefix theorem, real supremum argument, continuation logic and institutional interpretation rely on written reasoning. The historical causal counterfactual remains unverified. The first Lean draft failed, and a same-minute retry mismatch in the reference tests was corrected. [Self-audit](audits/epistemic-audit.md) documents both.

## Counterexamples

The strongest pair leaves the debtor willing, domestic floating money available to banks without bound, the contract authorized and settlement functional. A fiscal credit taking two ticks with one tick left fails. Change the lag to one and it succeeds. The issuer has no manufacturing shortage of units. It lacks timely usable fiscal funds.

Other pairs challenge explanation from outcomes. Two suppliers can both be unpaid when one treasury refuses a committed line and the other cannot obtain one. Two creditors can separately be paid from 100, each owed 60, while the second in priority remains unpaid in any complete attempt. The same domestic payment can succeed under a national regime and a monetary union using an ordinary bond sale. [All eight paired cases](models/counterexamples/README.md) specify changed assumptions.

## Empirical status

The [historical files](cases/historical-episodes.md) distinguish average exposure, due date, transfer and receipt. The [institutional audit](audits/institutional-audit.md) links each operation to [sources](sources.md).

* **United States.** CRS reports about 4,000 late retail checks worth roughly $122 million in spring 1979, alongside unaffected book-entry wires. Administrative problems fit this pattern. In May 2023 Treasury forecast insufficient resources by June 5 absent action. June 1 opening cash of $48,512 million plus deposits of $207,439 million less withdrawals of $233,059 million left $22,892 million. Congress suspended the limit June 3. Aggregate July 11 bill redemptions were $133,486 million. Neither the projection nor that later payment total identifies every deadline.
* **United Kingdom.** The April 9, 2020 Ways and Means announcement made a backstop more available. All 53 weekly observations still show £370 million. A May statement reported no use of the extension. The same series reached £19,892 million on December 31, 2008. Weekly stocks can miss offsetting transactions.
* **Ghana.** The exchange schedule identifies the cedi note GHGGOG062613 due February 20, 2023. A March 24 notice described coupon payments but left principal pending. A July 10 ministry table marks that principal paid. The exchange, old-note delay and later payment are distinct. The exact unpaid amount, receipt date and unused emergency options remain unresolved.
* **Greece and Italy.** Greece missed an IMF repayment expressed in SDRs in June 2015. A July bridge helped clear arrears. Italy's refinancing exposure in 2011 does not make it another instance of the same event. Neither treasury independently issues the euro.
* **Historical screen.** The 2025 BoC–BoE workbook has 44 issuer rows with positive local-currency default stocks since 1960 through preliminary 2024. The category includes coercive conversions and restructurings. It supplies leads, not a count of involuntary funding failures.

## Economic significance

Return to the invoice. Treasury has cash 20 and a recognized tax asset 80 against the 100 payable. The central bank holds bullion 220 against Treasury cash 20 and bank reserves 200. The bank holds these reserves against the saver's deposit 200. The saver owes tax 80 and has net worth 120. The supplier holds a receivable 100 with net worth 100. Delivery and tax recognition already occurred.

| How the missing 80 arrives | What gives way | Remaining financing claim after payment | Closing reserves |
|---|---|---|---:|
| Tax | Saver deposit, bank reserves and tax liability decline | Tax receivable extinguished | 220 |
| Bank buys a bond | Bank swaps reserves for Treasury debt | Bond 80 held by bank | 220 |
| Saver buys a bond | Saver swaps deposit for bond, bank transfers reserves | Bond 80 held by saver | 220 |
| Central bank advance | Central bank credits fiscal cash against a loan | Treasury owes central bank 80 | 300 |

At 11:30 financing is final. At 11:58 Treasury orders 100 transferred. Its cash falls to zero, the bank receives reserves and temporarily owes Treasury the funds in transit. At 11:59 the bank replaces that obligation with a usable deposit for the supplier. Treasury clears its transit asset and payable. The supplier replaces its invoice with a deposit. Net worth is unchanged by these settlement entries. With no new funds the transfer is rejected. A partial sale leaves debt outstanding even though the invoice is unpaid. [Complete entries](audits/accounting-audit.md).

Combining Treasury and central bank cancels fiscal cash and the advance. It leaves bank reserves and external securities visible. It cannot convey who may give the instruction. A household also needs a means of payment, but the available operations can differ profoundly.

## Causal significance

Tymoigne and Wray distinguish political restrictions and conversion promises and recognize actual US prefunding procedures. Nersisyan and Wray also argue that current procedures permit approved spending. Timely joint access makes the nominal mechanism intelligible. A current-procedure guarantee needs evidence that no relevant deadline can bind. Lavoie's critique of consolidation directs attention to precisely that sequence. Strategic default and inflation models study choices among costly routes. These accounts can predict the same completed transactions. [Competing arguments](audits/economic-audit.md).

Changing a binding access rule restores payment in the model. That is a controlled mechanism. Real auctions, legislation and rescues respond to stress. Their observed association with payments does not identify what would have happened otherwise. A domestic credit can be complete while purchasing power falls or imports remain unavailable.

## What we now know

Classify monetary powers before examining outcomes. Determine the required asset, authorization, reachable net proceeds and last execution time. A constructive path proves possibility. An exhaustive invariant can prove inability. Report a legal cause and a funding shortfall together when warranted. [Knowledge register](knowledge-register.md).

## What we still do not know

The reviewed records leave open whether fully cooperating issuers ever exhausted every timely route, how often backstops avert failures, what exact emergency powers could be used on particular dates and which continuation rules survive long periods of stress.

## Dependencies

Investigations 001 and 002 contributed the distinctions between feasible and selected outcomes and between comparisons and adjustment. No economic theorem was imported. Planned investigations 007–010 concern bank credit, inflation, rates and investment. Their conclusions remain open. Investigation 011 is a prompt. [Dependencies](dependency-register.md).

## Recommended subsequent investigations

First reconstruct the Ghana note from depository files, governing terms, intraday cash and contemporaneous emergency decisions. Then examine executable US alternatives at a fixed decision time. For 011, test whether each successful payment leaves a state from which the next can be made. Any finite horizon can be covered by choosing a sufficiently large finite lifetime limit in advance, while no such limit covers endless unit payments. The [2011 forecast analysis](investigation-011-implications.md) explains why a projected debt stock alone supplies neither a failure date nor a probability.

## Research limitations

This is a targeted investigation and self-audit. No exhaustive legal opinion, complete bilateral UK facility agreement, transaction-level census, original Ghana old-note deed, complete 1979 claimant file or directly verified full Romney broadcast was obtained. Contemporary reporting supports a conditional high-risk statement. Later remarks do not fill gaps in that interview. The equations idealize settlement and exclude price and behavioral feedback. Mathematical verification cannot supply missing institutional facts. [Open questions and reversal tests](unresolved-questions.md).
