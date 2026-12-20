# What if the Fed buys the bills?

Follow-up to [014](investigation.md) · 19 December 2026

> If bonds don't fund the USA, then why do we care if there's a shortage of buyers? The USA can buy its own bonds.

**A shortage of people willing to keep bills is different from a shortage of people able to buy and settle them at issue.** The original $100 example left the bill with the bank. That was one possible owner. If the Fed acquired the bill and exchanged all of it at maturity, Treasury would need no fresh $100 from the public for that principal. The original failed-rollover case assumes there is no such exchange.

## Whose account changes?

| Operation at par | Treasury cash | Other changes |
|---|---:|---|
| Bank buys a new $100 bill | +100 | Bank exchanges 100 reserves for a 100 bill. Fed shifts liabilities from reserves to Treasury. Treasury owes 100. |
| Fed then buys that bill from the bank | 0 | Bank receives 100 reserves and gives up the bill. Fed gains the bill and owes 100 more reserves. Treasury owes the Fed instead of the bank. |
| Fed exchanges the maturing $100 at par | 0 net | Old principal and new issue offset. No net cash goes toward new spending. |
| Hypothetical Fed subscription to a new $20 issue for cash | +20 | Fed acquires a new claim and credits Treasury. The bill and Treasury deposit cancel within the combined public sector. Spending moves the deposit to external bank reserves. |

The [Federal Reserve Act §14(b)(1)](https://www.federalreserve.gov/aboutthefed/section14.htm) prescribes the open market for Fed purchases of US obligations. The Board's [14 September 2012 FAQ](https://www.federalreserve.gov/faqs/how-do-the-federal-reserves-balance-sheet-measures-since-the-financial-crisis-relate-to-the-borrowing-decisions-of-the-federal-government.htm) explains purchases from the public. The [Fed’s balance-sheet description](https://www.federalreserve.gov/monetarypolicy/bst_frliabilities.htm) identifies which accounts are credited. The New York Fed's [Treasury Rollovers FAQ](https://www.newyorkfed.org/markets/treasury-rollover-faq.html), answers on the October 29, 2025 directive, operation and pricing, documents the exchange of maturing holdings through noncompetitive add-ons. Those awards take the auction price. An exchange of the Fed's own maturing holdings is distinct from subscribing for arbitrary additional cash financing. All sources accessed 19 December 2026.

A standing Fed bid can change demand **before** the auction. Dealers who expect to resell may bid even if they intend to keep nothing. The FOMC's [October 7, 1947 policy record](https://www.federalreserve.gov/monetarypolicy/files/fomcropa19471007.pdf) describes the 1942 policy of buying offered bills at a posted ⅜% rate and its discontinuation for bills issued from July 10, 1947. This historical policy is evidence for the mechanism. It does not demonstrate a permanent zero rate, unlimited dealer capacity or legal authority for direct subscriptions today.

## One deadline, checked separately

Use the original par and timing assumptions. Let c be available cash including receipts, p other payments, m maturing face and r the portion already held and actually exchanged by the Fed. Let d be attainable primary placement, h capacity to keep the new paper outside the Fed, and f the amount the Fed can buy by resale. At par, each unit of the new sale must either stay outside the Fed or be bought by it.

For this model a plan exists exactly when

```text
r ≤ m   and   p + m ≤ c + r + min(d, h + f).
```

Necessity follows from the two capacity constraints. For sufficiency issue the remaining shortfall, keep up to h and sell the balance to the Fed. The sale must settle first. Neither a later Fed purchase nor a loan to the bank is another credit to Treasury. When r=m and h=0, primary settlement and Fed purchases each have to cover the remaining new cash need. With m=r=100, c=0 and p=20, placing 20 and reselling 20 suffices. Zero placement fails even if the Fed offers to buy 1,000 in the secondary market. If p=0 the same exchange alone works.

This is conditional cash arithmetic. The capacities are jointly executable, divisible in whole units and include any necessary incentives, legal permissions and timing. No institutional entitlement to a standing par bid is assumed. Pure exchange presumes a working issuance process with an established price, even when our modeled tranche has zero new private placement. No claim that an entire auction can operate with no competitive price discovery. An authorized direct fiscal credit would instead use the earlier buyerIndependent result. This calculation leaves dealer response, borrowing limits and real effects open.

[Lean statements and proofs](verification/lean/FedPurchases.lean) · [Lean output](verification/logs/fed-purchases.log) · [Independent enumeration](verification/python/fed_purchases.py)
