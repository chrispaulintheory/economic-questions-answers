# When Does a Treasury Need a Buyer?

## Reproducing the research note

Use a POSIX shell, Lean 4.31.0 and Python 3.12. The Lean standard library and the Python standard library suffice. The toolchain pin is included. With both programs already installed and available on PATH, open the extracted replication directory and run

```sh
sh run.sh
```

The script treats Lean warnings as errors, checks for unfinished proofs and extra axiom declarations, prints the axioms of all ten results, rebuilds the two analysis files from archived government records and runs the numerical checks. It uses a temporary directory. No repository checkout, Mathlib installation, third-party Python package or network connection is needed. To check the files before replay, use `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`. The manifest covers all other files in this directory.

The reference run appears in `verification.log`. The Lean platform description can change across machines. Each of the two CSV comparisons should be true. The final line should read `All checks passed`. For the numerical portion alone, run `python3 -B check.py` with assertions enabled.

[The two auction and holdings tests](Romney.md) run in the same replay. The final three fetch.log entries record the December 27, 2026 downloads. The two large JSON responses were cross-checked on retrieval. The archive retains the selected TreasuryDirect fields and the original Treasury TIC file. Files prefixed NYFed are local prints of the original HTML. The command for the separate issuer/user model is `lean -DwarningAsError=true CurrencyIssuerVsUser.lean` from the repository root or the extracted ZIP root. The model has 13 results. Its source also appears in the web page.

For the website, from the repository root with Chrome and playwright-core (tested with 1.40.1) available, run `node papers/sovereign-payment-capacity-note/check-page.cjs`. It tests the live local file at 390 and 1280 pixels, including the reserve boundary and the embedded Lean text.

## Theorem guide

The two Lean files are independent work for this project. No proof is imported from the Formal Economics project. The original file uses only Std. Its companion imports that file. We make no claim about the priority of the results.

| Location | Statement and connection to the paper |
| --- | --- |
| SovereignPaymentCapacity.sequence | Under the stipulated top-up rule every finite sequence is funded, including zero receipts. The program calls its inflow `bid`. In the extension it is all usable inflows before new advances. The source is unchanged. |
| Liquidity.draws | The running maximum is the sum of its increments. |
| Liquidity.prefixes and total_mono | Every cumulative gap fits the cap exactly when the running requirement does. Cumulative nonnegative draws cannot decrease. |
| Liquidity.minimum | Proposition 1. A feasible plan exists if and only if the cap covers the minimum. The proof constructs a plan. |
| Liquidity.bridge | That plan’s next advance is the original top-up, and the resulting cash equals the recursive closing balance. |
| Liquidity.decisive | Proposition 2. The cap belongs to the stated interval exactly when the first payment schedule is feasible and the second is infeasible. This equivalence holds for arbitrary schedules. Holding the other flows fixed is part of the economic application. |
| Liquidity.once and splitDates | Cumulative effects of a single receipt and a later payment. The three sets of prefix inequalities also handle empty intervals and a maturity beyond the horizon. |
| Liquidity.window | For three supplied signed maxima, the interval reduces to the inequalities below equation (3). This part uses integer arithmetic with nonnegative cost and cap. |

The paper numbers events starting at 1. Lean numbers events starting at 0. In both, a prefix of length k includes the first k events. Lean's `Nat` subtraction truncates at zero. The running maximum of the truncated gaps equals the nonnegative part of the running maximum of the signed gaps. Signed gaps are retained for the maturity calculation. The cap applies to cumulative draws and never resets within a schedule. Each daily exercise starts a new schedule.

The axiom reports contain only standard Lean foundations, drawn from `propext`, `Quot.sound` and `Classical.choice`. The proofs neither establish the availability of credit in any country nor infer a probability of crisis. The example of responses to past advances is a pathwise interpretation of the finite-sequence theorem. It presumes a realized sequence of finite bills and receipts. The files contain no equilibrium existence theorem.

## Data and calculations

`inputs/` contains 13 public US Treasury records. `fetch.log` gives the SHA-256 digest and full request URL for each, retrieved December 20, 2026. The offline rebuild validates these records and the saved query specifications. Rounding, revisions and timing matter.

* `daily.csv` joins the Federal Reserve Account balances and the two Table II entries for cash issues and redemptions, in millions of dollars. The join uses all 241 matching statement dates from January 3 through December 15, 2011. It excludes the separate tax and loan account. See the March 31 and December 15 statements, tables I, II and III-B, in `inputs/20110331.pdf` and `inputs/20111215.pdf`. For December 15 the program also uses the Table II totals of 242,822 and 161,847, transcribed in millions. The published close controls the test. A one-million difference arises when the rounded flows are used.
* `inputs/auction.pdf` is the December 13, 2011 auction result. The manually entered subtotal accepted is $21,000,057,400 and the subtotal tendered is $74,206,867,000. Price per $100 is 99.819684. Accrued interest per $1,000 is $1.64835. Multiplying the accepted face amount by the two normalized fractions added together gives a hypothetical gross settlement amount. The separate Federal Reserve allotment is excluded. The Daily Treasury Statement does not identify that exact amount as a standalone net credit.
* `yields.csv` contains the ten-year par yield in percent from the five archived calendar-year files. The window runs from January 20, 2013 through January 19, 2017, inclusive. Only reported dates enter the maximum.
* `check.py` reconstructs Table 1, checks the timing inequalities against a cash simulation on 108,000 three-event combinations, and prints Table 2. Cash shock fractions are exact rationals. Positive medians exclude zero. The table rounds billions to two decimals, with half units rounded upward. A sign is robust to rounding of each input to the nearest million when its distance from zero exceeds (1 + share removed)/2 million. The check holds at all five tested shares. Cap comparisons count strict exceedances. Removing redemptions too is a separate sensitivity check that changes inherited promises and is excluded from the paper’s main exercise.

The stress test keeps all other entries fixed, including existing promises. It is silent on the likelihood of losing receipts, the behavior of buyers and the timing of payments within the day. Earlier simulated closes never become later opening balances.

## Optional fresh retrieval

With internet access and curl installed, choose a new destination that does not exist and run

```sh
python3 -B refresh.py ../treasury-refresh
```

This retrieves the records and reconstructs the two CSVs in the new directory. Compare the printed checksums and CSV comparisons with the archive. The live service may revise values, reorder output or change its endpoints. The archived inputs and `python3 -B refresh.py --offline ../treasury-rebuild` allow the original calculations to be repeated without contacting the service. The three PDFs supply cross-checks for the manual entries. The scripts do not use optical character recognition.
