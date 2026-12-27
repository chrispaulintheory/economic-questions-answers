# Inference tests

All examples use [defined domains](semantic-audit.md). Claims about every possible route apply only to an exhaustive menu.

| Inference tested | Failure and narrower replacement |
|---|---|
| Every issuer can always pay by the meaning of issuer | Definitional on an outcome test. Classify powers first. Pair B has issuer status independently of the payment. |
| Any issuer default must be voluntary | An agent who could have legislated earlier may now face no feasible action. Specify which agent, information and decision date. The slow facility fails even with consent. |
| The central bank can create reserves so Treasury can use them | The Step.issue transition increases bank reserves and bank borrowing. Cash stays fixed. A fiscal draw or an authorized onward transfer is missing. |
| Debt headroom guarantees sale proceeds | Bids may be absent, proceeds below face, delivery late or offsets required. A timely cleared issue can work. |
| The auction failed so payment is impossible | Set bid response to zero and enable the advance. Failure requires exclusion of all combinations. |
| Rules can change so they never bind | At 11:59 an amendment needing two minutes cannot authorize a noon draw (`RuleChange.notSufficient`), and a capped facility still fails if `p > b + cap` (`RuleChange.capBinds`). An effective change with timely consent and sufficient cap can work (`RuleChange.execute_iff_canPay`). |
| Unilateral domestic rule control guarantees payment | Refuted by both timing (`RuleChange.notSufficient`) and statutory ceilings (`RuleChange.capBinds`). Removing external vetoes never reduces feasibility all else equal (`RuleChange.fewerVetoes`), yet domestic control is neither sufficient nor necessary (`RuleChange.notNecessary`). |
| Any external veto guarantees payment failure | Refuted when opening cash covers the bill (`p ≤ b`) or when the outsider consents in time (`RuleChange.notNecessary`). An outside veto flips the outcome iff all four conditions of `RuleChange.vetoMatters` hold simultaneously. |
| Paid today means permanent solvency | Borrowing 80 and owing 120 tomorrow against 81 defeats it. Require continuation. |
| Missed means impossible | An unexercised binding line produces the same record. Conversely a standing automatic debit can pay despite an official's wish to stop it if cancellation is unavailable. |
| All willing actors can pay | With a binding prohibition public consent alone changes nothing. With an independent veto success may be possible but not assured. |
| A legal cause excludes a financial cause | In the restricted case adequate exogenous cash restores success and an earlier law amendment can also restore it. These interventions identify distinct margins. |

Fix the contract, information, responses and technology. In one controlled test add cash only. In a second, allow the legal route with no extra initial cash. In a third repair the bank, and in a fourth release the instruction. With no money and a broken final hop, neither cash nor repair suffices alone. With both restored the supplier receives the deposit. Hence failure of a single intervention to restore delivery does not exclude causal contribution. In a model admitting voluntary payment, willingness selects an actual history rather than enlarging technological capacity.

For nested menus Hstanding ⊆ Hjoint ⊆ Hreform where amendments are optional, success propagates to larger sets. Impossibility propagates down. A refusal under lawful discretion separates the first two. An effective statutory change separates the next two. Compulsory new restrictions, new market behavior or a different start state can break nesting. [Proofs and converse tests](mathematical-audit.md).
