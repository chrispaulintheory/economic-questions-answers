# Reassessment of Investigation 001

The project record at investigations/001-demand-and-price includes the main paper, proof guide, Price.lean, assumptions, dependencies, knowledge and unresolved questions. The [replay](verification/logs/prior.log) checked all 21 printed results. The prior dependency on 002 concerned the justification for imposing downward demand. Every conditional implication below survives. This revision changes the basis for application. It does not amend 001.

Use a for old and b for new clearing price, E=D−S for excess desired units, a root for zero excess. Order means across the same price domain.

| Prior result | Demand input | Interpretation after 002 and remaining test |
|---|---|---|
| exactTest, THM-001-A gap | No new root at or below a, or positive E₁(a) with antitone E₁ and an attained root | Exact exclusion needs no slope. Antitone excess is sufficient. Even mildly rising demand could be outweighed by supply. Measure the gap or relative slopes directly. |
| A localShift, conventional | New weakly falling D, weakly increasing S, strict demand gain at a with no greater offer there | Fixed buyers with suitable income responses can supply the first premise. Rational choice alone cannot. Old D need not slope down. The linear example remains an illustration. |
| THM-001-B atNew | Old weakly falling D and rising S with old deficit at b | Establish old shape only, or check the one-sided implication directly. A shift at b and unchanged supply can give that deficit. New behavior by itself cannot validate old shape. |
| THM-001-C weakPrice, quantity | New D antitone, strictly increasing S and weak excess at a. Output order only requires ordered prices and unchanged monotone supply. | Weak price order survives under those conditions. Neither price nor output must rise strictly. Test strict offer order separately in 003. |
| THM-001-R relationPrice, relationStrict | All relevant cross-price selections ordered, an excess pair at a, and disjoint choices there for strictness | Fixed-target selections have the strong order. Ordinary tie-breaks or observed sales need independent verification. Check which offers and orders can actually meet. |
| THM-001-S extrema | Ordered antitone gaps with attained extreme roots | Still a paper result. A single root selection need not track extrema. Check attainment and selection in 005. |
| THM-001-P producer and THM-001-I profitOrder, weakID | Fixed feasible production menu or increasing profit differences across quotes | No buyer slope needed for the abstract inequalities. If derived from sales, demand levels, marginal changes and costs must support profit differences. A downward curve alone cannot guarantee them. |
| CEX-001-B and C | Falling example schedules, horizontal offers or capped transactions | Equality or shortage remains possible even with falling plans. Identify capacity, rejected orders and quote rules. |
| CEX-001-D and E | Assumed orders in average-cost pricing or two decreasing schedules in profit optimization | Falling average quotes and a best quote of 7→6.5 survive. The slope premise can hold in particular models. Pass-through, profit objective and new curve shape need evidence. |
| CEX-001-F | Falling offers or concurrent supply shifts | A falling demand restriction alone cannot rescue the claim. Test supply jointly. |
| CEX-001-G adjustment, cycle | E=14−2p with proportional price update | At gain 1, 5→9→5 persists despite a falling gap and unique root 7. The update is assumed. Estimate delay and gain in 005. |
| CEX-001-H risingDemand | S=p and 2p−3 shifting to 2p−2 on [2,4] | Roots 3→2 remain valid. The next construction gives a separate optimizing origin for the sign. It does not derive these exact lines. |
| CEX-001-I | Sales confounded by shifts | Still unidentified. Even a known individual response does not recover the market shock. Observe exogenous supply variation or independent demand evidence. |

## An optimizing example for the open demand premise

Let one buyer have cash 18 and rank by min(8x+2y−C,x+y). At each p in [2,3] the crossing is feasible and uniquely best by the opposing slopes. For C=38 then C=39 obtain D₀=20/(7−p) and D₁=21/(7−p). The largest proposed x is 21/4 and 3 times that still costs less than 18. Thus D₁>D₀ everywhere. The change in C is a change between schedules. Within each schedule tastes stay fixed. Give the seller a fixed offer of five units.

Solving D=5 yields unique prices 3 and 14/5, respectively. A positive excess at the old price coexists with a lower new clearing price. The gap is increasing and the new intersection would repel under positive proportional price adjustment. This is a conditional equilibrium comparison, with the other good and income exogenous. It says nothing by itself about which price will be observed. [Exact checks](verification/python/extend.py) cover both roots and 21 prices per ranking. The algebra covers the continuum. Lean covers the old optimum throughout.

No empirical incidence estimate in 001 is revised. Its evidence on hotels, grocery prices, transfers and sellers cannot be repurposed as a fixed-income household slope estimate. Carry forward the open issues about market weighting, price institutions and selection. Require an independent estimate or a defensible maintained assumption for D in each application.
