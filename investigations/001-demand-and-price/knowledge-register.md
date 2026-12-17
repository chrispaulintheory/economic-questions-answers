# Knowledge register · 001

Version 1 · 17 December 2026. Identifiers are stable. All entries originate here. Single-letter premises refer to [ASM-001](assumptions-register.md). See the [proof map](verification/lean/README.md), [models](audits/mathematical-audit.md), [empirical review](audits/empirical-audit.md) and [dependency register](dependency-register.md). Formal and calculated entries carry no empirical frequency claim. E numbers refer to [sources](sources.md).

| ID and English claim | Operational meaning and assumptions | Classification and check | Scope, significance and remaining dependency |
|---|---|---|---|
| DEF-001-1 · Demand has increased | D₁(p)>D₀(p) throughout common P under U | Stipulated strong definition. Alternatives in semantic audit. | Desired quantities, unobserved off price. Distinguish from sales. 002,004. |
| DEF-001-2 · Plans match | D(p)∩S(p) nonempty under C | Definition of clearing for sets | Leaves selection and timing open. 005. |
| ID-001-1 · Inventory reconciles | I′=I+y−x with exhaustive flows, no spoilage | Accounting identity. C checked in Python | Requires common units and boundary. No seller reaction follows. |
| Q-001-1 · Demand necessarily raises price | All eligible mechanisms imply b>a, or b≥a | Ambiguous English, both universal mathematical readings refuted by CEX-001-E | No general frequency established. Specify transaction rule and horizon. |
| THM-001-A · A shortage can force a higher clearing price | X,C,N,G give b>a. L,F,D,S suffice with clearing. | Conditional theorem. Lean gap, localShift. Paper one-sided refinement. | E1 compatible. Actual schedules unresolved. 002–005. |
| THM-001-B · Old shapes can suffice | E₀(a)=0>E₀(b) with old D weakly falling and S weakly rising | Conditional theorem. Lean atNew | New shift at b under fixed supply implies deficit. No adjustment claim. |
| THM-001-C · A weak shift can prevent a fall | D₁(a)≥S₁(a), D weakly falling and S strictly increasing, new root | Lean weakPrice. Weak quantity order via quantity for fixed monotone supply and higher price | Strict output needs an actual supply increase. 003. |
| THM-001-R · Sets can preserve order | R and common new choice imply b≥a, disjoint sets at a give b>a | Lean relationPrice and relationStrict | A horizontal offer permits equal prices. No identification of actual ties. |
| THM-001-P · A price taker offers no less | P, higher price and cross-feasibility imply y≥x | Lean producer | Fixed menu essential to exchange proof. Does not prove increasing MC. 003. |
| THM-001-I · Optimal prices can be ordered | O,I, greatest new optimum or strict increments | Lean weakID, profitOrder. T3 separately checks log condition. | Weak result, no inference that response is strict or firms follow it. |
| CEX-001-B · More orders can clear at the same price | B example, c=4, K=12. D changes 10−p to 14−p. Quantities 6 to 10. | Lean horizontal and paper supply proof | Refutes strict necessity under clearing with ties. Does not refute THM-001-A. |
| CEX-001-C · A shortage need not raise the quote | B,M. At 4 orders 14 exceed 10 available by 4 | Exact computational example C | Nonclearing institution. E5 supports availability concern only. |
| CEX-001-D · Falling unit averages can lower quotes | AC+2, F=36, output 6 to 12. Quote 14 to 11. | Paper fixed points and Python | Constant marginal cost. Needs pass-through. 003. |
| CEX-001-E · A seller can cut the optimal price | O, c=2. D changes 12−p to 22−2p on [2,9]. Best price 7 to 6.5. | Lean allSigns, linearBest. Python. Strict global counterexample | Refutes both universal signs under optimization. E2 has different mechanism. |
| CEX-001-F · Clearing can occur lower | S=16−2p with D gaining 2, or S=p shifting by 6 against gain 4 | Lean descending and movingSupply, exact examples | Reversed offer slope or joint shifts. Each breaks a different premise. 003. |
| CEX-001-G · The unique price need never be reached | T with k=1 and p₀=5. 5 ↔ 9 around 7 | Lean cycle and adjustment. Paper recurrence | Comparative statics cannot identify convergence. 005. |
| CEX-001-H · Demand shape matters | S=p, D from 2p−3 to 2p−2, p from 3 to 2 | Lean risingDemand | Logical exception with rising schedules. Ordinary incidence unknown. 002,004. |
| CEX-001-I · Sales and prices cannot identify a shift | I experiment p=x=5+h, ΔD=2h or 0 | Algebra and Python | Need independent variation or rejected orders. No empirical prevalence. |
| THM-001-S · Multiple roots can preserve order | E₁≥E₀, both antitone with attained root extrema | Paper theorem A, finite illustrations H | Extremes weakly ordered. Arbitrary selections can reverse. 005. |
| EMP-001-1 · Some event prices rise | Conditional average room rate up $19.93, Indianapolis 2010–19 | Observational econometric evidence E1 | Hotel rates and composition. No universal causal inference. |
| EMP-001-2 · Some peak prices fall | Seasonal retail price changes on average negative in Chicago chain | Scanner evidence E2 | Margins matter. Anticipation and promotions limit explanation. |
| EMP-001-3 · Transfer form matters | Nine foods, in-kind minus cash −3.9%, cash vs control +0.2% imprecise | Experimental estimate E4 under Z | Local program effect, no exact zero or universal fixed-supply effect. |
| EMP-001-4 · Price and output adjustment differ | Review frequency exceeds reset frequency in median UK responses. Hiring can follow procurement. | Survey E3 and quasi-experiment E6, supporting context E5,E7 | Different samples, no pooled parameter. 003,005. |
| HYP-001-1 · Demand usually raises prices | Probability of a positive intervention effect >1/2 for defined market weights and horizon | Unresolved empirical hypothesis | E1–E10 do not define a representative population of shifts. |
| Q-001-2 · Government spending necessarily causes inflation | G→A→persistent weighted index growth | Unsupported inference from 001 | Requires macro premises A. 007–010. |
