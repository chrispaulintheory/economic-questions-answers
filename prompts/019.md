Formal Economics Investigation 019

# Does increasing the money supply necessarily cause inflation?

## 1. The question we are trying to answer

Suppose the United States makes every authorized dollar payment on time, leaves the overnight policy rate at zero permanently and issues only 13-week Treasury bills. Now suppose the Federal Reserve buys those bills from the banks, leaving banks with reserve balances instead. The recipients of government payments have already been paid in both cases.

**Whose purchasing power has changed? Who will spend more, on what, and why would anyone raise a price?**

Now change the experiment. Instead of exchanging one financial asset for another, the government makes an additional payment directly to a household. Then consider a commercial bank making a loan of the same amount. Trace each transaction until you can explain which balances changed, which purchases occurred, what was produced and which prices, if any, changed.

Use these cases to investigate the general proposition that increasing the money supply necessarily causes inflation. Establish the strongest version that survives logical, mathematical, institutional and empirical scrutiny. Give equal attention to what would falsify it and what would support it.

Answer five distinct questions.

1. Is an increase in money **sufficient** for a rise in the general price level?
2. Is an increase in money **necessary** for a rise in the general price level?
3. What changes when the outcome is **sustained inflation** rather than a one-time price increase?
4. Under what conditions does faster money growth **cause** higher inflation than would otherwise have occurred?
5. Would replacing Treasury bills with reserves change inflation if government payments, taxes and administered interest rates followed the same paths?

Do not assume that the answer to any one question settles the others.

## 2. Start with the existing research

Follow [AGENTS.md](../AGENTS.md) and the relevant material in foundations/. Inspect Git status and preserve existing work. Save the verbatim prompt and the investigation under `investigations/019-money-supply-and-inflation/`. Work incrementally. Do not commit or push without authorization.

Proceed directly to 019. Investigations 015–018 are not prerequisites. If an argument needs a result from an unfinished investigation, establish the required part here or label it as an assumption.

Inspect the following work before relying on it.

- [001](../investigations/001-demand-and-price/executive-summary.md) and [002](../investigations/002-price-and-quantity-demanded/executive-summary.md) on demand, offers, transactions and price adjustment. Explain what changes when moving from one market to an aggregate price index.
- [011](../investigations/011-government-deficits-and-sovereign-solvency/knowledge-register.md) and [012](../investigations/012-own-currency-payment-capacity/knowledge-register.md) on fiscal policy, nominal payment capacity and purchasing power. Identify any earlier inflation results that depended on an assumed price equation.
- [014](../investigations/014-zero-rate-treasury-bills/investigation.md), its [Fed purchase supplement](../investigations/014-zero-rate-treasury-bills/fed-purchases.md), [Q-014-3](../investigations/014-zero-rate-treasury-bills/knowledge-register.md) and the [zero-rate Treasury bill essay](../papers/can-america-pay-its-bills-with-zero-interest-t-bills-essay.md). Inspect the actual proofs and reproduce any inherited result used as a premise. Identify exactly where the earlier accounting models stop explaining economic behavior.

Discover and inspect the local Formal Economics repository read-only. Search its definitions, theorem statements, proof dependencies, translation ledgers, documentation and known issues for relevant work on money, prices, index numbers, exchange, production, equilibrium and dynamics. Record revisions, locations and limitations. Keep new formalizations in this project.

## 3. Decide what the claim means before testing it

Prepare a translation ledger. For each substantive reading, preserve the original wording, source, selected variables, units, timing, quantifiers, assumptions, omissions and what would count as a counterexample.

### Money

Distinguish currency held by the public, bank reserves, the monetary base, spendable bank deposits and defined broad aggregates such as US M2. Identify issuers and eligible holders. Treat Treasury bills and other liquid assets separately. Explain how results change if a proposed definition includes them. Distinguish the stock of money from credit, income, wealth and expenditure flows.

Specify whether an increase means a one-time addition, a higher permanent level, a temporary acceleration, sustained positive growth or growth faster than real output. Identify the operation that changes the quantity and who receives the balance.

### Inflation

Distinguish a relative price change, a change in the price of a fixed basket, a rise in an aggregate price index, ongoing inflation and an acceleration of inflation. Treat asset prices separately. Explain the differences between CPI, the PCE price index and the GDP deflator. Include a small multi-good example in which the choice of index matters.

If an author defines inflation as monetary expansion, classify that statement separately and investigate what the author predicts about purchasing power.

### Necessity, prediction and causation

Write separate propositions for contemporaneous movement, a specified lag, an eventual response, a long-run average relationship and a causal intervention. State the horizon and comparison path before evaluating each. Allow for the possibility that prices rise after money increases but rise by less than they would have otherwise, or that a monetary intervention prevents deflation while observed prices remain stable.

## 4. Reconstruct the strongest competing explanations

Consult original sources. Start with Irving Fisher's exchange equation, Milton Friedman's restatement of the quantity theory and his public claims about inflation. Verify their actual wording, definitions, time horizons and qualifications. Check whether the transactions in the original equation match the final output used in modern presentations.

Compare those claims with at least one explicit account of endogenous bank money, one model of nominal spending and productive capacity, and one account of costs, markups or distributional conflict. Examine Warren Mosler's specific claims about the price level and the inflation consequences of substituting reserves for securities. Trace any claim about the behavior of actual firms or banks to supporting evidence.

For each explanation, identify what changes first, how decisions transmit the change, what sustains it, what brings it to an end and which observation would distinguish it from a rival. Where two explanations can describe successive stages of the same episode, show how. Avoid assigning an economist a stronger claim than the source warrants.

## 5. Audit the equation of exchange

Begin with the proposed representation

$$
M_t V_t = P_t Y_t.
$$

Define the monetary stock and its measurement interval, velocity, nominal expenditure, price index and real output. Establish when the two sides refer to the same transactions. Explain any normalization, averaging or chain-index conventions needed for empirical use.

1. Investigate the case in which velocity is defined retrospectively as nominal expenditure divided by money. Identify what can be deduced without a behavioral equation. Test whether the resulting relationship can distinguish the direction of causation.
2. Derive exact finite-change conditions for the price level to rise, remain constant or fall. Give necessary and sufficient conditions within the stated domain. Distinguish exact growth factors, log changes and approximations. Investigate equality, zero denominators and the limits of proportional reasoning.
3. Hold velocity and real output fixed, then relax each restriction separately and jointly. Replace fixed velocity with a specified demand for money or spending rule. Let production respond to orders. Identify which conclusions survive.
4. Compare a one-time increase in money with indefinite growth. Derive the long-run result under explicit bounds or growth assumptions on velocity and output. Examine whether the result concerns average inflation, inflation in every period or convergence to a particular rate.
5. Search for two causal models that produce the same observed paths of money, prices and output but respond differently to an intervention. Explain what additional evidence would distinguish them.

A path obtained by choosing prices and calculating velocity afterwards can test an accounting implication. For a causal counterexample, also provide an independently specified mechanism generating the path.

## 6. Follow the money through the economy

Construct a small stock-flow-consistent economy with Treasury, the central bank, commercial banks, households and producing firms. Give opening balance sheets. Track deposits, reserves, securities, loans, taxes, income, expenditure, sales, inventories and production. Reconcile both sides of every transaction. Show the separate institutions before consolidating them.

Run paired experiments from identical initial conditions wherever possible.

| Experiment | Change to introduce | Question to resolve |
|---|---|---|
| Bank asset swap | Fed buys an existing Treasury bill from a bank | Which private balance becomes newly spendable by a household or firm? |
| Nonbank asset swap | Fed buys the same bill from a household through its bank | How do deposits, reserves and the seller's portfolio change? |
| Fiscal transfer | Treasury makes an additional payment to a household | How much becomes expenditure, debt repayment or retained balances? |
| Government purchase | Treasury orders additional goods or services | How does direct demand compare with a transfer of the same size? |
| Bank lending | Bank creates a loan and deposit, followed later by repayment | How do gross money, net financial positions and expenditure evolve? |
| Supply disruption | Productive capacity or an essential input falls | Can the price level rise with unchanged money? What would sustain the rise? |

For the central comparison inherited from 014, hold the fiscal payment stream, taxes, initial private wealth and relevant administered rates fixed. Compare banks holding zero-yield bills with banks holding zero-interest reserves. Preserve maturities and settlement timing. Then allow differences in collateral use, liquidity, interest income, credit decisions and portfolio preferences one at a time. Identify the precise conditions for identical price paths and construct a case in which the paths diverge, if possible.

Keep the financing of a given payment distinct from the decision to make an additional payment. Explain any transaction that requires powers outside ordinary US arrangements.

## 7. Explain how prices actually change

Build at least one explicit dynamic model in which sellers set prices and quantities, buyers decide how much to spend and realized transactions respect budgets and available goods. State the order of events. Introduce inventories, idle capacity, bottlenecks, adjustment delays and expectations only as needed to distinguish mechanisms.

Compare the same monetary intervention under spare capacity and binding capacity. Permit firms to respond through output, inventories, prices, queues or rationing. Explain why the selected response occurs. Examine what happens when new balances go to recipients with different spending propensities or are used to purchase existing assets.

Attempt to construct and verify all of the following.

- Money increases while the general price level remains constant or falls.
- Money increases and the price level rises once, then stabilizes.
- Sustained money growth and sustained inflation occur together.
- A price increase precedes monetary expansion.
- The same measured increase in money produces different inflation outcomes under different institutions or recipient behavior.

For each case, identify the exact proposition challenged, its domain, economic plausibility and evidential status. If a case is impossible under a stated set of assumptions, prove why. Avoid using an assumed inflation equation to prove the relationship it already contains.

## 8. Test the claims against evidence

Before choosing favorable examples, record the hypotheses, monetary aggregates, price measures, timing, lags, sample windows and criteria for contradictory evidence. Use the United States as the primary case. Examine the years around the 2008 financial crisis and the 2020 pandemic, including the subsequent inflation and disinflation. Place both in a longer historical series. Include a serious test of the strongest long-run monetary claim using appropriate evidence from sustained high-inflation episodes.

Use primary Federal Reserve, Treasury, BLS and BEA data and documented historical sources where practical. Record series identifiers, definitions, frequency, units, revisions, transformations, retrieval dates and breaks in measurement. Check especially for changes in deposit classification. Avoid treating mechanically constructed velocity or overlapping year-over-year changes as independent evidence.

Track the monetary base, deposits, broad money, nominal spending, real output, prices and relevant supply conditions together. Separate descriptive timing, predictive performance and causal identification. Investigate reverse causality, simultaneous fiscal and monetary actions, policy responses to expected inflation, shifts in money demand, imports and supply disruptions. Examine credible contrary evidence and at least one empirical design that attempts to identify an independent monetary intervention. State what that design actually identifies.

If the evidence cannot distinguish competing explanations, report the unresolved question and specify the observation or research design that would help resolve it.

## 9. Formal verification and adversarial review

Use Lean where practical. Prioritize the exact price-change conditions, the conditional proportionality claim, counterexamples to necessity and sufficiency, the distinction between a level shift and continuing inflation, and the conditions under which the two 014 financing arrangements produce identical outcomes. State the original English proposition beside each formal target.

Check non-vacuity, signs, time indices, stock-flow consistency and boundary cases. Preserve statements, proofs, dependency versions, commands, actual diagnostics, failed attempts and axiom reports. Check for admitted proofs and hidden assumptions. Reproduce substantive calculations independently in Python, using exact arithmetic where possible. Preserve data, scripts, seeds and tolerances.

Actively try to overturn the preferred conclusion. In particular, test whether an apparent counterexample merely changes the definition of money, shifts the time horizon, assumes a fall in velocity, suppresses a price response by construction or mistakes observed inflation for a causal effect. Apply equivalent scrutiny to every proposed proof of inevitability.

## 10. Educational presentation and deliverables

Create a locally runnable experiment titled **“Where did the new money go?”** Let readers choose the transaction, recipient, willingness to spend, spare capacity and price response. Show the balance sheets, money measures, spending, production, price level and inflation rate over time beside an unchanged baseline. Allow readers to switch between a one-time intervention and a recurring one. Test the displayed results against verified cases. Label illustrative parameters and distinguish them from empirical estimates.

Preserve a self-contained report, executive summary, source and translation records, assumption and knowledge registers, audit findings, reproducible code and data, Lean proofs, actual verification logs, educational materials and a manifest. Provide a single replay command and update the cumulative project registers with collision-free identifiers. Preserve earlier conclusions and document any revisions explicitly.

## 11. Required final answer

Begin with a direct plain-English answer to the original question. Return to the opening Treasury bill example and explain, transaction by transaction, whether the change gives anyone a reason or an opportunity to bid up the price of goods.

Provide a compact verdict table covering each definition of money, the price outcome, the time horizon, the conditions required, the verification status and the empirical evidence. Separate what follows from accounting, what follows from behavior, what has been observed and what remains causally unresolved.

End with the strongest defensible formulation of the relationship between money and inflation, the strongest surviving objection to it and the next observation that would most improve our understanding.
