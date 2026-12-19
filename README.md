# Sovereign payment capacity

## Economic question

Can a government that has unrestricted, timely access to issuance of its own currency run out of that currency solely because private lenders refuse to finance it?

On December 19, 2011, Mitt Romney reportedly warned that if Barack Obama were reelected, the United States faced a “very high risk” of a crisis similar to those of Greece or Italy before the end of his second term. [Justin Sink's contemporary report, reproduced by Warren Mosler](https://moslereconomics.com/2011/12/21/romney-us-could-face-financial-crisis-like-greece-italy-if-obama-is-reelected/), records the prediction. The complete broadcast and original transcript were not authenticated. Romney had also linked spending and borrowing to the European crisis and the prospect of an unavailable bailout in his [November 4, 2011 speech](https://www.presidency.ucsb.edu/documents/remarks-the-americans-for-prosperity-conference-washington-dc).

## Formal proposition

Every bill in any finite sequence can be paid in full when the issuer can create the entire remaining nominal funding shortfall at each payment date, including when market funding is zero.

The model uses nonnegative integers in a fixed monetary unit.

- `cash` is the available opening balance.
- `bill t` is the nominal amount due at payment date `t`.
- `bid t` is the market funding available at that date.
- New currency issuance equals the shortfall, `bill t - (cash + bid t)`, with subtraction truncated at zero.
- `closing` is the balance after funding and payment.
- `Executes bill bid n t cash` means all of the next `n` bills are funded in sequence.

The assumptions are that all obligations are denominated in the currency the issuer can create, issuance has no quantitative or timing constraint, market funding is available for settlement, and settlement succeeds. These are institutional and mathematical modeling assumptions. Feedback from issuance into future bills and market funding is abstracted into arbitrary input sequences.

## Result and scope

[SovereignPaymentCapacity.sequence](SovereignPaymentCapacity.lean) proves the proposition by induction on the number of bills. At each date, the available balance, market funding and newly issued currency together cover the bill. The proof applies to every finite horizon, every opening balance, and arbitrary bill and funding schedules, including zero market funding at every date.

Classification: conditional mathematical theorem. Payment capacity follows from the assumed issuance rule. Its applicability to actual government institutions requires separate evidence. The theorem establishes nominal funding capacity within the model. It leaves the probability of Romney's broader crisis forecast, actual legal and operational authority, inflation, exchange rates, real resource availability and other sources of financial crisis unresolved.

## Research provenance

The [Formal Economics repository](https://github.com/formal-economics/formal-economics/tree/0747db1a64949b3b1d744fa76eb46898fca7d518) was inspected as a research reference. Its consumer budget constraints and Walras' law were examined for comparison. No matching sovereign payment or settlement theorem was identified, and the proof here was developed independently. The only Lean import is `Std`.

## Independent verification

Install Lean through [elan](https://github.com/leanprover/elan). From this directory, run

```sh
lean --version
lean -DwarningAsError=true SovereignPaymentCapacity.lean
```

The pinned version is Lean 4.31.0. The proof uses only Lean's bundled standard library. The file also prints the theorem's foundational axiom dependencies. No Mathlib or Lake project is required.

Verification was run independently against the official Lean 4.31.0 release (commit `68218e876d2a38b1985b8590fff244a83c321783`) with warnings treated as errors. It exited successfully and printed

```text
'SovereignPaymentCapacity.sequence' depends on axioms: [propext, Quot.sound]
```

These are standard Lean foundational axioms. The theorem is formally verified.
