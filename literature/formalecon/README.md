# Can we independently check FormalEcon proofs?

On 19 December 2026 I replayed two short textbook proofs whose logical content can be checked with Lean core. This is a targeted test of public proof text. It gives no estimate of the fraction of valid proofs or of how the proofs were produced.

## What follows from the assumptions?

Ariel Rubinstein, [Lecture Notes in Microeconomic Theory, second edition](https://arielrubinstein.tau.ac.il/Rubinstein2007.pdf#page=17), Lecture 1, printed pp. 3 and 5, accessed 19 December 2026. The author's 172-page PDF contains both claims. The repository cites a 194-page 2025 revision that I did not independently compare.

For every distinct pair, a person names one winner or reports a tie. Reversing the question preserves the answer. Two successive strict preferences imply a strict preference, and two successive ties imply a tie. The Lean function also accepts identical arguments but its laws and these two claims only use distinct alternatives. In the following table ≻ denotes the reported winner and ∼ a tie.

| Upstream ID | Conditional theorem for three distinct alternatives | Example satisfying the premises |
|---|---|---|
| L01-C1 | A ≻ B and B ∼ C imply A ≻ C | A ranks first, B and C tie for second |
| L01-C2 | A ∼ B and B ≻ C imply A ≻ C | A and B tie for first, C ranks last |

For the first claim, a tie between A and C would force a tie between A and B. A win for C over A would force C to beat B. Both contradict the given answers. Only a win for A remains. The two mixed rules are deductions. Neither is a field of the preference structure. The examples show that each rule can apply. Observed choices, causal mechanisms and the prevalence of consistent answers remain outside the proof.

## Evidence and reproduction

Song et al., *FormalEcon* (arXiv 2612.23709v2), Table 3, p. 27, and data availability, pp. 37–38. See the [pinned source](https://github.com/formal-economics/formal-economics/blob/0747db1a64949b3b1d744fa76eb46898fca7d518/book/lean/Rubinstein/Lecture01/Preferences.lean#L87-L297) and [assumption record](https://github.com/formal-economics/formal-economics/blob/0747db1a64949b3b1d744fa76eb46898fca7d518/ledger/book-reference/Lecture01.md#L10-L95). The upstream project pins Lean 4.31.0 and Mathlib fabf563a7c95a166b8d7b6efca11c8b4dc9d911f.

Run from the economic-questions-answers root with Python 3 and Lean 4.31.0 on PATH, specifying the checkout location. An optional second argument gives the Lean executable path.

```sh
python3 literature/formalecon/replay.py ../formal-economics
```

[Script](replay.py) · [Successful run](replay.log). The script checks the local file against the pinned Git object. It uses lines 27–297, including the actual definitions and both proof bodies. The initial standalone attempt failed because Lean core could not parse Mathlib's `Type*`. In the successful standalone replay an explicit universe `u` and `Type u` replace that notation. No proof step or economic hypothesis changed. This bypasses the project imports and does not certify the compiled modules in their original environment.

Both statements passed. [Lean's axiom check](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) reported only propositional extensionality (`propext`). A separate exhaustive Python check on three alternatives found 13 admissible tables and six ordered triples across those tables for each antecedent, with no violations. The general result rests on the Lean proofs. The finite check tests that the premises have examples.

For a full project audit, rebuild the pinned modules with their declared dependencies, compare the precise types and definitions against the source, and check transitive axioms for each named target. Separate original claims, revised claims, counterexamples and open statements. A successful build alone can include placeholders.
