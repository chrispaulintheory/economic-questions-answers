# Formal evidence map

[Capacity.lean](Capacity.lean) • [Journal.lean](Journal.lean) • [Combined run](../logs/replay.log) • [English and translation choices](../../audits/translation-ledger.md)

New proofs only. From the investigation directory run `lean -DwarningAsError=true verification/lean/Capacity.lean` and the same command for Journal.lean with Lean 4.31.0. Only Std is imported. The theorem types, including every binder and proof term or tactic, are preserved in those files. Neither depends on Mathlib or prior economics theorems. The executable proof checks cover mathematical claims about the specified data, not the completeness of institutions.

| Target from prompt §12.2 | Precise result and dependencies | Non-vacuity or boundary |
|---|---|---|
| 1. Can a bill be funded? | Capacity lines 5–18, cutoff and leastFunds use natural arithmetic. edges uses cutoff | 20,100,80 and neighboring failure. Zero and surplus |
| 2. Can the route be executed? | Lines 22–64. route composes Path.start, Step.draw, Step.settle using access. Existence of an accepted instruction and finality are operational rules | fast in timing supplies the premise |
| 3. Can the issuer fail? | Lines 55–100. issues witnesses a bank loan. noAccess is induction over Path. institutional uses noAccess and route. blocked applies institutional | closedRule, actual initial history, authorization implicit in settle |
| 4. Do separate plans combine? | Lines 134–141. competing uses one common plan set with cap 100. foresight at 142–148 witnesses the response problem separately | (60,0), (0,60), binary responses |
| 5. Do books balance? | lines 113–133. books is induction across all reduced steps. posting is signed stock-flow arithmetic. Journal lines 1–30 allEntries proves the five unit changes for any six integer flows | Cash-only, advance and issue paths. Nonzero detailed entries checked in supplement.py |
| 6. What is lost? | lostDecision lines 102–109 uses timing, issues and blocked. Journal.consolidated cancels reciprocal positions in nets | Identical initial state in both worlds. One external projection cannot determine reachability |
| 7. Is unrestricted issue enough? | route and institutional for all amounts. timing removes only timely access, issues remains true | lag 1 vs 2 with slack 1 |
| Horizon extension | Journal.noCommonLimit, rollover lines 37–45 | Quantifier reversal and a natural-number cash step only. Infinite economic construction is written separately |

The four equations of Balanced track Treasury cash against borrowing and deposits paid, C's liability total against private and public lending plus an opening offset, bank reserves against bank borrowing and deposits, and supplier deposit plus invoice. They are financial invariants in the projection. Journal.entries uses signed changes. Its proof permits infeasible magnitudes as an algebraic identity. Guard and chronology checks are separate.

For each target #print axioms reports the transitive foundation set. The union is propositional extensionality (propext), classical choice (Classical.choice) and quotient soundness (Quot.sound). Some proofs use fewer or none. No extra economic axiom, admitted obligation or native computation oracle was found. [Validator](../tests/validate.py) matches every declaration to the transcript and checks source and axiom allowlist. This does not verify Lean's kernel or the operating system.

[First failed build](../logs/lean-first.log) records a broken structure-update layout, extra dependent-pattern binders and failure to synthesize decidability for the access witness. Repaired field layout and patterns and simplified with the actual rule values. No change to economic premises. Only [successful rerun](../logs/lean-second.log), [supplement](../logs/journal.log) and combined transcript support proof claims.
