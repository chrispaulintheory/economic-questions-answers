# Proof guide

[Price.lean](Price.lean) includes the complete statements, quantified premises and proofs. [Final output](../logs/lean.log) lists 21 successful checks. All depend on a subset of propext (propositional extensionality), Classical.choice and Quot.sound (quotient soundness). No additional economic axiom, sorryAx or admitted step occurs in the final reports. The [first pass](../logs/first-pass.log) records a failed conjunction proof. A separate demand subproof fixed the error without changing the economic premises. The obsolete list of initial queries in [directives](../logs/directives.txt) belongs only to this draft.

All entries test “does increased demand necessarily increase prices?” or an explicitly identified premise. Letters refer to the [mathematical audit](../../audits/mathematical-audit.md). P and Q are linear orders where used. They may be subtypes restricting feasible prices and quantities. Numerical statements on reals sometimes prove identities beyond the economic range. The stated economic domains apply to the interpretation.

| Lines and names | Question and verified content | Interpretation boundary |
|---|---|---|
| 11 exactTest | When are all new roots higher? Exactly when none lies at or below a. | Arbitrary predicate. No existence. |
| 17 gap | Does positive excess at a force higher clearing? Yes with antitone excess and a root. | A. Only the new gap matters. |
| 23 localShift | Is extra demand at a enough? Both states clear, supply does not increase at a, new demand falls weakly and offers rise weakly. | A. No old slope premise. |
| 35 atNew | Can old shapes suffice? Old clearing and old excess supply at b imply a<b under old shape restrictions. | A. Derive that deficit from the new shift separately. |
| 41 weakPrice, 47 quantity | Does weak excess suffice with strict supply and weakly falling demand? Yes for weak price order. Monotone unchanged supply preserves weak quantity order. | A. No strict output guarantee. |
| 51 relationPrice, 61 relationStrict | Can ties be admitted? An excess pair at a plus cross-price order excludes lower common choices. Disjointness at a excludes equality. | B. The second result takes the weak comparison as input. |
| 66 profitOrder, 79 weakID | Do increasing profit differences prevent a price fall? Strict increments suffice for any maxima. Weak increments suffice with greatest new choice. | E. weakID uses the property that all choices scoring at least g(b) lie at or below b, implied by greatest optimality. |
| 72 producer | Can a higher market price reduce a price taker's output? No under the two displayed cross-optimality inequalities for fixed cost. | B. Optimizing a quote is a different decision. |
| 88 conventional, 95 horizontal | Can prices rise or stay fixed? Checks intersections and shift for A, and feasible quantities, dominance and zero margins for B. | B’s supply characterization uses the additional sign proof. |
| 100 descending, 106 risingDemand | Can a clearing price fall? Shift and exact root characterizations under reversed slopes. | D and H. Restrict respectively to [2,8] and [2,4]. |
| 112 profitIdentity, 115 Best, 118 linearBest, 125 allSigns | Which prices globally win? Square identity, strict global optimality at a feasible vertex for c=2, and simultaneous strict gains with optima 8, 7 and 6.5. | Best is a definition. AllSigns uses the vertex theorem. E’s domain is [2,9]. |
| 140 adjustment, 147 cycle | Is convergence automatic? Error multiplier, unique root and both legs of a two-cycle. | G. Induction and convergence classification are paper deductions. |
| 143 movingSupply | Can joint shifts reduce price? Checks strict demand gain and two clearing equalities with price fall. | G. No investment behavior inferred. |

The [upstream queries](Upstream.lean) and [output](../logs/upstream.log) are separate. See [repository audit](../../audits/repository-audit.md) for exact source meanings. No optimizer or root was silently assumed to exist in the counterexamples. Explicit witnesses in A, B, D, E and H also guard against vacuous use of the abstract implications.
