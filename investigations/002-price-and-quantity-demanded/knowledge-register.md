# Knowledge register · 002.1

17 December 2026. All entries concern whether an increase in price reduces quantity demanded. IDs link to [assumptions](assumptions-register.md) by suffix. The last column gives significance and scope. Mathematical rows report model implications only, with no measured prevalence. Empirical rows have no Lean status. [Proof guide](verification/lean/README.md), [derivations](audits/mathematical-audit.md), [sources](sources.md) and [dependencies](dependency-register.md) supply the underlying record.

| ID and proposition | Interpretation, formula and premises | Classification and support | Use and limit |
|---|---|---|---|
| DEF-002-1 · Does buying fall? | Cash choice X(P,m) versus cheapest acceptable h(P,u), versus trades min(orders,stock) under simple rationing | Definition, semantic ambiguity, [terms](audits/semantic-audit.md) | Specify exposure and outcome before a sign test |
| DEF-002-2 · How strong is a fall? | b<a, b≤a, Pr(b<a), mean response, elasticity pXₚ/X | Distinct definitions. Last needs differentiability and X>0 | A local statistic cannot certify every finite change |
| THM-002-A · Affordability contracts | P,B imply new budget contained in old and m/q<m/p for positive m,p | Lean contraction, maxFall | Upper bound only |
| THM-002-B · Protection gives weak order | T implies (Q−P)·(b−a)≤0. Add P for bₖ≤aₖ. S characterizes strictness | Lean dualVector, dualOwn, strictIff | Every minimizing pair, no existence or transfer policy |
| THM-002-C · Rebuy protection suffices | P,E and protected choice reaches old score within Q·a | Lean weakComp and compensatedBest. W route in Lecture 5 | No claim about final cash without more |
| THM-002-D · Cash can be ordered | Protected c≤a and N give b≤a. Exactly b−c≤a−c for weak order, strict analog | Lean split, bridge, finiteLaw, exactOffset | Sufficient income test, no claim of global necessity |
| THM-002-E · Transferable payoff | Q and P imply b≤a | Lean quasiLaw | Includes discrete menus, ignores changing continuation values |
| THM-002-F · A strict cash law exists | U=xy, B positive m,p. X=m/(2p) | Lean productBest, productFall | One family only |
| THM-002-G · Summation preserves order | A gives Σbᵢ≤Σaᵢ | Lean market. Strict component corollary on paper | Does not supply A. See 004 |
| THM-002-H · Higher clearing under a gap | G with common monotone supply and ordered new demand implies higher root | Lean clearing and 001 replay | Conditional state comparison only |
| THM-002-I · Local decomposition | Smooth compatible selections give Xₚ=hₚ−XXₘ | Paper by differentiation | No derivative promise at a kink |
| REP-002-1 · Can observed choices fit a ranking? | Finite positive linear budgets, exhaustion and GARP | Cited Afriat representation, [analysis](audits/revealed-preference-audit.md) | Existence under local nonsatiation, no unique forecast |
| CEX-002-A · Cash can rise in quantity | Stable staple ranking, m=18, 2≤p≤3. X=20/(7−p) | Lean giffen, intervalOpt, intervalRise, revealedRise, stapleIncreasing. Exact vertices | Refutes strict and weak necessity, preserves pairwise consistency |
| CEX-002-B · No change | Capped benefit x=2 at both prices. Cheapest matched units x=1. Binary ticket v>p | Lean flatCash, flatDual, ticket | Ordinary and compensated strict claims fail separately |
| CEX-002-C · Curvature cannot guarantee the sign | R, smooth C=38 gives 4.277→5. C=20 gives 0.677→0.5 despite inferiority | Paper, numerical derivative and root checks | Smooth counterexample, no field calibration |
| CEX-002-D · A market can reverse | Two staple buyers 8→10. Redistributing fixed total cash gives 1.8→82/15 with downward individual schedules | Lean twoBuyers, second paper and Python | Different failures of A. 004 remains open |
| CEX-002-E · Same past, different future | Two rankings fit A and B. At 2.5 choose 10/3 versus 40/9 | Constructive and rational arithmetic | Fit cannot identify preferences or causality |
| CEX-002-F · More desired, lower clearing | D₀=20/(7−p), D₁=21/(7−p), S=5. Roots 3→2.8 | Paper and exact checks, [001 report](investigation-001-implications.md) | Drops ordered excess. No adjustment inference |
| CEX-002-G · Other channels | At price 2→3 changing ticket value 1→5 or product money 18→30 increases purchases | Arithmetic, experiments I and J | Drops U or B. No fixed-ranking Giffen inference |
| EMP-002-1 · A positive staple response | Hunan lower baseline staple share subgroup +0.466 (.159), I | Experimental evidence, J&M Table 3 | Site and subgroup, full sample less precise |
| EMP-002-2 · Negative means | Peak energy use responds to incentives. Petrol synthesis −.09 short, −.31 long | Experimental and meta-analytic evidence | Methods, products and periods differ |
| EMP-002-3 · Exact rationalization sometimes fails | 29% GARP failures on five budgets | Experimental evidence, Février and Visser | Joint measurement and behavior test |
| EMP-002-4 · Other inputs can matter | Beliefs, labels, status, resource timing and persistence | Study-specific experimental and observational support in [evidence review](audits/empirical-audit.md) | No common elasticity implied |
| HYP-002-1 · Declines predominate in some settings | Pr(b<a)>1/2 for stated sampling design | Unresolved empirical hypothesis | No universal frequency estimate |

The assumptions register classifies additional maintained propositions. [Q-002-1 through 9](unresolved-questions.md) record unknowns. Revision from the earlier standalone draft adds an interval proof, revealed-choice and external evidence tests, and the completed 001 linkage. No prior record is overwritten.
