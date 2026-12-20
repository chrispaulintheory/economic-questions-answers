# The supplier's ledger

[Every posting and balance](../models/balance-sheets/journal.csv) • [Generator](../verification/python/accounts.py) • [Checked outcomes](../verification/logs/books.log)

## Starting after recognition

One closed financial boundary. T is Treasury, C central bank, B commercial bank, S supplier and H saver, investor and taxpayer. No outside financial claims. Bullion is an inert nonfinancial asset unavailable for fiscal sale or transfer in this window. No revaluation. A previously consumed service created expense and a payable at T and revenue and a receivable at S. The tax assessment was also previously recognized. This phase contains no new income or expense. One bank suffices.

| 09:00 | Assets | Liabilities | Net worth |
|---|---|---|---:|
| T | Cash at C 20, tax 80 | Invoice 100 | 0 |
| C | Bullion 220 | T cash 20, B reserves 200 | 0 |
| B | Reserves 200 | H deposit 200 | 0 |
| S | Invoice 100 | — | 100 |
| H | Deposit 200 | Tax 80 | 120 |
| T+C alternative | Bullion 220, tax 80 | Reserves 200, invoice 100 | 0 |

Zero-valued lines are retained in the CSV. For every named financial instrument the holder's asset and obligor's liability use the same quantity. This is a design invariant. The separately checked journal tests each unit's debits against credits, reconstruction from opening stocks, nonnegative positions and A=L+W with independently fixed opening W. A debit increases an asset or reduces a liability. A credit does the converse.

## Alternative funding instructions final at 11:30

Each cell gives debit / credit, each side 80. Blank cells imply no change. Each transaction is assumed authorized only in its own scenario. All new instruments are at par with no accrued interest, fee or revaluation in this window.

| Route | T | C | B | H |
|---|---|---|---|---|
| Assessed tax collected | cash / tax | reserves / T cash | H deposit / reserves | tax / deposit |
| Sale to bank | cash / bank bond | reserves / T cash | bank bond / reserves | — |
| Sale to saver | cash / saver bond | reserves / T cash | H deposit / reserves | saver bond / deposit |
| Hypothetical advance | cash / advance payable | advance / T cash | — | — |

In the first three rows C transfers an existing liability between account holders. A tax cancels a receivable, a sale creates a future debt. H's purchase runs down both deposits and bank reserves. B's own purchase leaves H's deposit unchanged. In the last row C creates a liability against a new claim on T. Treasury borrows, even though consolidation removes the advance. For the partial sale substitute 79 in every bank-sale entry. The underwriting limit alone never enters assets.

## Same payment in each successful history

* At 11:58 the operator authenticates the standing instruction. T debits funds in transit and credits cash 100. C debits T cash and credits reserves 100. B debits reserves and credits a liability to T for funds in transit 100. This first step is final between institutions. Under this particular agency arrangement the supplier still has its original claim.
* At 11:59 B debits transit and credits S's accessible deposit 100. T debits invoice payable and credits transit 100. S debits deposit and credits invoice receivable 100. These linked entries are atomic in this example. A rollover, inaccessible balance or replacement IOU lacks the promised effect without assent or an alternative contractual rule.

At noon S has 100 on deposit, T cash is zero and reserves are 220 for tax or either sale, 300 for the advance. H's deposit is 120 for tax or saver purchase, 200 otherwise. T's tax receivable remains 80 except after collection. The loan or security remains 80 except with tax. All W changes are zero. The spending decision and subsequent settlement must not both be counted as expense. Gross fiscal flows do not by themselves measure a sector's change in financial wealth.

## Failure and consolidation

No funds leaves 20 cash and 100 owed. A partial issue produces 99 cash, 79 new debt and 100 still owed. A late bank sale leaves 20 through noon, then 100 cash and 80 debt at 12:01. No implicit retry. With an outage after reserve transfer T has a transit claim and still owes 100. B has a matched obligation to T. No invented reversal or appropriation lapse. All closing positions appear in the CSV including unchanged counterparties.

The public rows remove T cash and C advances in both stocks and postings. The advance funding event has no external entry. Tax collection reduces public reserves and tax assets. A bond sale replaces reserves with bonds. The final payment substitutes reserves for the invoice through the temporary transit claim. Deposits are liabilities of B. Changing the reporting boundary does not let T instruct C or waive approval, collateral, law or cut-offs. Pair B in the [casebook](../models/counterexamples/README.md) has identical opening books and opposite feasibility. In the smaller Lean books opening offsets are represented by b and p, tax and bullion are omitted and transfer and discharge are one step. The CSV is the more detailed accounting test.
