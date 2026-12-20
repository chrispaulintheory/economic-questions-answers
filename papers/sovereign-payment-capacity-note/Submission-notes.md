# Author’s notes before submission

Keep this sheet outside the review manuscript. This is a short research note prepared without a named journal or byline. The Word document is editable. The PDF preserves the reviewed layout. The working text is in [manuscript.md](manuscript.md). Supply [Replication.zip](Replication.zip) as the research supplement if the chosen journal accepts it.

## What to tell an editor

The note asks when losing a buyer for a government security can prevent payment in the government’s own currency. It identifies the exact interval of available credit in which a given sale makes the difference. It tracks the payments created by that sale, verifies the argument in Lean, and compares a lost auction with the much larger loss of an entire day’s issue receipts. The December 2011 warning motivates the question. The paper separates the arithmetic of a cash shortage from evidence about its probability.

A suitable venue would publish short papers on monetary institutions, government finance or computational methods. The strongest editorial objection is that the unlimited-credit theorem follows immediately from the assumed availability of funds. The paper acknowledges this, credits earlier mathematics and focuses on the limited-credit test, maturity calculation and reproducible application. The literature review does not establish a first formalization. Avoid a claim of priority.

## Decisions for the human author

1. Select a journal and check its current scope, word limit, reference style, blind review rules, supplementary file rules and policy on AI assistance. The draft uses full citations in linked footnotes. Adapt the references if a separate bibliography is required.
2. Supply the byline, affiliations, corresponding author, contact information and any required identifiers in the format the journal specifies. Verify authorship, contributor roles, acknowledgments, funding, competing interests and data availability before making declarations.
3. Compare this submission against the longer drafts in the parent folder, especially the two versions of [Sovereign payment capacity and government borrowing](../sovereign-payment-capacity-and-government-borrowing.md) and the [zero-rate Treasury bills manuscript](../zero-rate-treasury-bills-and-sovereign-payment-mechanics.md). Their circulation and submission status are unknown. Resolve overlap, prior dissemination and permissions before certifying originality or exclusive submission. The manuscript omits a byline, but the proof text may be discoverable if it has been posted publicly.
4. Review the mathematics, code, data transcriptions and source attributions personally. The December wording rests on a contemporaneous account reproduced by a third party. A second account supports the interview date. This evidence does not establish that Romney explicitly predicted a failed auction or missed payment. If a full recording becomes available, compare the context against section 1. The historical yield comparison tests a single benchmark. It is insufficient to validate or falsify a stated probability.
5. Check the journal’s disclosure wording before use. A factual starting point is “OpenAI Codex assisted with literature and source searches, drafting and editing, Lean formalization, Python programming, data processing, and preparation of the replication archive.” Add the specific model, dates and details requested by the journal. Describe human review and responsibility only after that review has taken place.

## Verification record

The unmodified starting result is [SovereignPaymentCapacity.sequence](replication/SovereignPaymentCapacity.lean). The [companion file](replication/Liquidity.lean) extends it. The [replication guide](replication/README.md) maps the results and documents which inputs were transcribed. The [verification log](replication/verification.log) records proof dependencies, exact data reconstruction and numerical checks. These are internal checks, with no external peer review implied.

The quantity most open to misinterpretation is 56 out of 241. It counts separate negative simulated closes when all cash issue receipts disappear, other entries stay fixed and the opening balance resets each day. It cannot be read as a frequency of failed auctions, days of actual default, or an estimate of crisis risk. Withholding the December 13 auction subtotal is a different experiment. The paper keeps the two calculations separate.
