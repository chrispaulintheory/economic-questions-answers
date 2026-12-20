# Can America Pay Every Bill at Zero Percent Interest?

*A computer proof tested one of modern economics' boldest proposals—and uncovered a surprisingly clear answer about where the government's money actually comes from.*

---

Every couple of years, Washington stages the same high-stakes drama. The federal government approaches its borrowing limit, politicians warn that the country is running out of money, and commentators wonder aloud what would happen if Wall Street or foreign investors suddenly stopped buying U.S. Treasury bonds. To most people, the fear sounds like plain common sense: if a family spends more than it earns, it has to borrow someone else's savings. If the lenders walk away, the checks bounce.

Then along comes an idea that sounds like it belongs in an alternate universe.

For years, the economist and former hedge-fund manager Warren Mosler—one of the founders of Modern Monetary Theory (MMT)—has argued that a country that issues its own currency plays by completely different plumbing rules. In a 2021 interview and a 2024 presentation at the University of Leeds, Mosler laid out a startlingly bare-bones blueprint for U.S. government finance: lock the Federal Reserve's policy interest rate permanently at **zero percent**, offer **member banks unlimited zero-interest overdrafts** at the Fed, and stop selling 10-year and 30-year Treasury bonds altogether. Instead, fund the entire federal government using nothing longer than **three-month Treasury bills** (alongside a Fed bid for older long-term bonds).

To mainstream ears, this sounds either like an accounting sleight of hand or a recipe for an immediate funding collapse. To MMT advocates, it is a straightforward consequence of the fact that the United States creates the very dollars it spends.

Instead of settling the argument with dueling op-eds, we tried something more disciplined: we translated the core plumbing of Mosler's proposal into **Lean 4**, a mathematical proof checker normally used by computer scientists and mathematicians to verify airtight logic line by line—and paired it with more than 119,000 automated accounting tests.

What the computer proved is more interesting—and more nuanced—than either side's talking points.

---

## The \$100 Trick That Isn't a Trick

Start with the simplest possible question: suppose the U.S. Treasury needs to pay a contractor \$100. And suppose *nobody* has any money to start with. The Treasury's checking account at the Federal Reserve sits at **\$0**. The banking system's reserve account at the Fed sits at **\$0**. No taxpayer has paid a dime, and no household has stashed away \$100 in savings to lend to Uncle Sam.

Can the government still pay the contractor by selling a single 13-week Treasury bill at zero percent interest?

Watch what happens in four ordered steps:

| Step | Treasury's Account | Bank's Reserves at Fed | Bank's Loan from Fed | 13-Week Bills Held by Bank | Contractor's Bank Deposit |
|---|---:|---:|---:|---:|---:|
| **Start** | \$0 | \$0 | \$0 | \$0 | \$0 |
| **1. Fed lends \$100 to the bank** | \$0 | \$100 | \$100 | \$0 | \$0 |
| **2. Bank buys a new \$100 Treasury bill** | \$100 | \$0 | \$100 | \$100 | \$0 |
| **3. Treasury pays the contractor \$100** | \$0 | \$100 | \$100 | \$100 | \$100 |
| **4. Bank repays its \$100 loan to the Fed** | \$0 | \$0 | \$0 | \$100 | \$100 |

Pause and look at the final row.

The contractor has \$100 in the bank. The bank holds a \$100 Treasury bill as an asset backing that deposit. The Federal Reserve's loan has already been paid back in full. And the entire sequence happened without a single dollar of pre-existing bank reserves, without a single pre-existing household saver, and without selling a 10-year or 30-year bond.

This tiny four-step table explains why economists talk past one another when they argue over whether "bonds fund the government." Look closely—*both* descriptions of what just happened are literally true at the same time:

- **Did the public sector create the dollars used to buy its own debt?** Yes. Every reserve dollar used in Step 2 was created by the Federal Reserve in Step 1. The private banking system did not need to own a single dollar beforehand.
- **Did selling the Treasury bill fund the Treasury's checking account?** Also yes. Under ordinary U.S. rules, the Treasury's account at the Fed is kept separate from commercial banks' accounts. In Step 2, the Treasury's spendable balance rose from \$0 to \$100 strictly because it sold a debt security.

That single distinction cuts through years of confusion. "Currency-issuing governments don't need pre-existing private savings" and "the U.S. Treasury gets cash from selling securities" are not contradictions. They are two halves of the same accounting ledger.

---

## The Real Test Arrives Thirteen Weeks Later

If the story ended at Step 4, the argument would be over. It doesn't.

A 13-week Treasury bill is a promise to pay \$100 back in thirteen weeks. When Week 13 arrives, the Treasury's checking account is back at **\$0**, and it owes the bank **\$100**.

This is where the proof checker separates wishful thinking from hard arithmetic.

**Scenario A: Buyers keep showing up.**  
Suppose the banking system is willing to buy a brand-new \$100, 13-week bill at full face value ("at par"). Then the exact same four-step dance repeats on Week 13: the Fed lends the bank \$100 for the day, the bank buys the new bill, the Treasury uses the \$100 to redeem the old bill, and the bank repays the Fed before sundown. The contractor still has \$100 in the bank, the bank now holds a fresh bill due in Week 26, and the Treasury finishes the day back at \$0.

Our Lean proofs confirm that—under these stated rules—this cycle can continue **indefinitely**, for *any* schedule of dollar payments the government makes, without ever issuing a long-term bond and without ever paying a penny of interest.

**Scenario B: Buyers don't show up.**  
Now suppose that in Week 13, nobody buys the new bill—and the Treasury has no other cash or direct credit line. Even though the interest rate is zero, the Treasury has \$0 and owes \$100. **The payment fails.**

More surprisingly, even *steady, positive* demand for Treasury bills isn't automatically enough. Suppose the government spends \$1 every week forever, collects no taxes, and buyers are willing to purchase at most some fixed cap—say, \$10 worth of bills every single week. Because every bill comes back due 13 weeks after it is sold, the Treasury's net funding from bills can never exceed the sum of the last 13 weeks of sales (\$130 in our example). Once cumulative deficits pass that rolling 13-week ceiling (plus whatever cash Treasury started with), **even the smartest possible auction schedule mathematically runs out of road.**

Refinancing old bills keeps the ball in the air, but it cannot manufacture extra net borrowing room beyond what buyers are willing to hold at one time.

---

## Why "Zero Percent" Doesn't Force Anyone to Buy

At this point, a defender of the zero-rate proposal might object: *If banks can borrow from the Fed at zero percent, why wouldn't they happily buy a zero-percent Treasury bill?*

Because "free financing" is not the same thing as "free to hold."

Think of a bank's balance sheet like shelf space in a warehouse. Even if a supplier lets you borrow money at 0% to stock a box of goods that you can return in three months for the exact same \$100 you paid, you will still *lose money* if storing the box costs you even \$1 in regulatory capital, fees, or operational friction—unless holding the box gives you at least \$1 of extra convenience (for example, as top-grade collateral).

Our computer proof formalizes this exact gap:
- A permanent **0% overnight policy rate** is mathematically consistent with an indefinite 13-week bills-only system.
- **Zero financing cost alone does not guarantee that buyers will pay \$100 for a \$100 bill.** If holding costs exceed noncash benefits by even a sliver, a rational buyer will refuse to buy at \$100 and will only break even at a discount (say, \$99). And even when costs and benefits balance out to zero, the buyer is merely *indifferent*—indifference doesn't guarantee taking trillions of dollars of paper every quarter.

Real U.S. auction history illustrates this nicely. In October 2015, the Federal Reserve kept its target interest rate range unchanged at 0% to 0.25%. On **October 13, 2015**, the Treasury auctioned \$20 billion in 91-day bills at exact par: a **0.000%** discount rate, selling for **\$100.000000** per \$100 of face value, with zero purchases by the Fed. Just six days later, on **October 19, 2015**, under the very same Fed policy range, the Treasury auctioned \$26 billion of 91-day bills—and while the *median* bid was still 0.000%, the auction cleared at a **0.015%** high discount rate, or **\$99.996208** per \$100.

Those two auctions show two truths at once: zero-interest, full-par U.S. bill sales are not science fiction—they have actually happened—and yet clearing prices still wiggle even near zero. What two \$20–26 billion auctions under a temporary low-rate band *cannot* tell us is how the market would behave if the entire multi-trillion-dollar U.S. debt stock were permanently compressed into 13-week bills.

---

## "Wait—Why Can't the Fed Just Buy the Bills?"

Whenever this topic comes up, almost every sharp reader asks the same follow-up question: *If the U.S. government creates dollars, why would we ever care if private investors stopped buying bills? Couldn't the Federal Reserve just buy them itself?*

To answer that cleanly, we wrote a second Lean proof—and it revealed that "the Fed buys the bills" actually bundles together **three very different operations**:

1. **Direct credit to the Treasury (an overdraft at the Fed).**  
   If the law allows the Federal Reserve to simply credit the Treasury's checking account whenever it runs short—with no cap, no interest, and no required payback date—then **private bond buyers become genuinely unnecessary**. Our proof verifies that under this rule, the Treasury can pay *every* authorized dollar bill forever even if private investors buy literally zero securities from Day 1 onward.  
   Notice the catch: this is a **different institutional power** than Mosler's member-bank overdraft line. Under current U.S. law, the Government Accountability Office has explicitly noted that the Treasury cannot plan on Fed overdrafts because the Fed lacks statutory authority to lend directly to the Treasury.

2. **Rolling over bills the Fed already owns.**  
   Suppose the Fed already owns that maturing \$100 bill from Week 0, and on Week 13 it simply exchanges the old bill for a new \$100 bill at par (something the New York Fed regularly does for its maturing holdings through noncompetitive add-ons). That neatly avoids needing \$100 of fresh cash from the public to pay off the old bill—so the Week 13 rollover crash disappears. **But it raises \$0 of new cash for new spending.**

3. **Standing ready to buy bills from banks right after the auction (the secondary market).**  
   Under Section 14(b)(1) of the Federal Reserve Act, the Fed buys Treasury securities in the open market from private holders, not directly from the Treasury. During World War II (from 1942 until July 1947), the Fed famously posted a standing offer to buy any Treasury bills offered to it at a fixed ⅜% rate. A standing Fed bid can persuade banks and dealers to buy bills at auction even if they have zero desire to *keep* them on their books overnight.  
   Our follow-up proof captures the exact boundary of this trick: when the Fed rolls over its own maturing bills and buys the new supply in the resale market, **private investors do not need to retain a single new bill.** Yet somebody *still* has to buy and settle the new bills at the primary auction first. If primary auction settlement drops to zero, even a \$1,000 standing Fed bid in the secondary market puts **\$0** into the Treasury's checking account.

In short, a shortage of investors willing to *hold* Treasury bills is a very different problem from a shortage of buyers able to *settle* them at auction—and only direct Treasury credit eliminates the auction step altogether.

---

## What a Computer Proof Can—and Cannot—Decide

It is tempting, when a computer verifies 32 mathematical theorems and checks 119,085 accounting combinations without a single error, to declare victory for one economic tribe or another. That would be a mistake.

Formal verification is like an X-ray of an economic argument: it shows you the exact skeleton, which bones carry the weight, and where the fractures are. Here is what the X-ray clearly shows:

**What we now know (within the modeled accounting rules):**
- Long-term government bonds are **not mathematically necessary** to pay every scheduled dollar obligation.
- Pre-existing private savings or bank reserves are **not mathematically necessary** to buy new Treasury bills when the central bank provides intraday zero-cost liquidity to banks.
- Zero interest rates and free bank funding **do not automatically guarantee** continuous refinancing or par auction demand.
- Making the government truly independent of bond buyers requires **direct fiscal credit** to the Treasury, which is logically and legally distinct from lending to member banks or buying securities in the secondary market.

**What remains genuinely open in the real world:**
1. **Current U.S. law.** Today's U.S. system separates the Treasury and Fed accounts, imposes a statutory debt ceiling, caps single-bidder competitive auction awards at 35%, and requires collateral at the Fed's discount window. Moving to Mosler's full package would not be a flick of a switch; it would require concrete legal and operational changes.
2. **Real-world auction demand.** How many trillions of dollars in 13-week bills would banks and dealers actually accept at \$100 per \$100 of face value—especially during a financial panic or regulatory squeeze? Math cannot answer that; only empirical evidence and market-structure analysis can.
3. **Inflation, exchange rates, and the real economy.** Paying every *dollar* bill on time is a statement about nominal accounting, not about the price of groceries, the strength of the dollar abroad, or the stability of the banking system. Whether a banking sector holding trillions in zero-interest 13-week bills behaves differently from one holding zero-interest reserves or 30-year bonds—and what that means for inflation and financial stability—remains an open empirical question.

The deeper lesson of putting a controversial macroeconomic proposal through a mathematical proof checker isn't that the government can spend without consequences, nor that the federal budget works like a household checkbook. It is that once we clear away the myths about *where the dollars come from*, we can finally focus on the questions that actually matter: law, market behavior, and real economic resources.

---

*Want to inspect the machinery behind this essay?*  
- Read the full academic working paper: [Zero Interest Rates, 13-Week Treasury Bills, and Sovereign Payment Mechanics](zero-rate-treasury-bills-and-sovereign-payment-mechanics.md)  
- Try the interactive rollover simulator: [Interactive Rollover Experiment](../investigations/014-zero-rate-treasury-bills/website/index.html)  
- Inspect the machine-checked proofs: [Bills.lean](../investigations/014-zero-rate-treasury-bills/verification/lean/Bills.lean) (28 theorems) and [FedPurchases.lean](../investigations/014-zero-rate-treasury-bills/verification/lean/FedPurchases.lean) (4 theorems)  
- Explore the full research record: [Investigation 014](../investigations/014-zero-rate-treasury-bills/investigation.md) and [Fed Purchases Follow-up](../investigations/014-zero-rate-treasury-bills/fed-purchases.md)
