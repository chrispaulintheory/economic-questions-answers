# 002 · Does an increase in price necessarily cause people to purchase less of a good?

**No.** Suppose you have 18 for two foods. One costs 2 per unit and the other costs 1. If the first price rises to 3, the most you can buy of that food falls from nine units to six. But suppose you were buying only four. Five is still possible. To buy five now you must cut the second food from ten units to three.

Would anyone prefer that switch to the remaining alternatives? Yes, under a single consistent ranking of foods. The buyer can be worse off and still buy more of the first food. This investigation establishes exactly how that can happen, when an increase is impossible and what evidence about real households can tell us.

## 1. Which question does a demand curve answer?

A schedule gives the number of units someone would choose at each price. The classroom graph usually slopes down. Movement along it varies the price while holding the other inputs fixed. A shift changes the schedule itself, for example when income changes. [OpenStax, ch. 3](https://assets.openstax.org/oscms-prodcms/media/documents/Economics2e-OP_s2jF42u.pdf#page=86) presents this distinction. [Emerson’s intermediate treatment](https://open.oregonstate.education/intermediatemicroeconomics/open/download?type=pdf#page=98) develops the resource and substitution effects. A curve such as x=10−p on prices from 2 to 5 builds the decline into the equation. It illustrates its consequences. Deriving a sign requires independent premises.

Fix one decision maker, unit, quality, place, date, opportunities, beliefs, available cash, other prices and access to credit. Raise the effective price paid for the first item. A planned affordable quantity differs from an unconstrained wish, an order, a fulfilled purchase or the amount actually used. Ten sales at a store with ten units could represent orders for ten or a hundred. Orders can go into storage. We begin with the plan.

Write x and y for the two amounts, p for the first price and m for cash. Measure money in units of the second good. The budget set consists of all x,y≥0 with px+y≤m. Under the new price q>p, every affordable basket still costs at most m at the old prices because px+y≤qx+y. The reverse need not hold. With positive prices and cash the ceiling m/q is strictly lower than m/p. This proves a restriction on opportunities. It gives no order between two chosen quantities below those ceilings.

## 2. Attempt a proof from choice

A buyer ranks baskets. A utility function assigns a higher score to a better basket. Here the numbers record an ordering, without measuring pleasure. Ordinary or Marshallian demand maximizes that score among affordable baskets. A unique choice gives a function. Keeping all equally good choices gives a correspondence.

First let the score be xy. With positive money and price, buying some of both beats any zero product. Spend the whole budget and substitute y=m−px. The resulting score is

    mx−px² = m²/(4p) − p(x−m/(2p))².

The square is nonnegative and vanishes only at x=m/(2p). This proves a unique global optimum and a strict fall. It is possible to justify a slope from behavior in this model. Now change only how baskets rank, keeping each buyer’s own ranking fixed across the price comparison.

| Buyer’s score, with m=18 | Best at 2 | Best at 3 | First quantity |
|---|---|---|---|
| xy | (4.5,9) | (3,9) | Falls |
| min(4x,8)+y | (2,14) | (2,12) | Unchanged |
| min(8x+2y−38,x+y) | (4,10) | (5,3) | Rises |

For the second buyer the benefit rises rapidly to two units and then stops. On the budget line the gain per extra x is 4−p before two and −p afterward. The optimum is exactly two at both prices. A ticket costing less than its value can also remain worth buying across a whole price range.

The last buyer trades off two food objectives, one putting greater weight on the staple. The lower score counts. The exact numbers illustrate preferences, without presuming a measured physiological threshold. Both scores increase in either good. Their minimum is continuous and concave. Its upper sets are intersections of half spaces. The ranking is complete, transitive and convex. Since both goods help, spending is exhaustive. On the budget line at 18 the first expression becomes (8−2p)x−2 and the second 18+(1−p)x. For 2≤p≤3 one rises in x and the other falls. To the left of their crossing the lower score rises. To the right it falls. Hence the crossing gives the unique global best basket.

    x = 20/(7−p)       y = 18−px

The quantity lies between four and five and costs at most 15. For every price increase within that interval, x rises. The score falls from 14 to 8. This is Giffen behavior, an increase in ordinary own-price demand with income and other relevant inputs fixed. At the higher price, relieving the shortfall by giving the buyer four extra units of cash restores the old basket. Without that money the buyer gives up variety to maintain the other objective.

### Does the corner in the score explain the result?

A smooth score gives the same verdict. Consider U=−exp(C−8x−2y)−exp(−x−y). Its gradient has positive components. Its Hessian is a negative weighted sum of the outer products of the independent vectors (8,2) and (1,1), with positive weights. Hence it is strictly concave, with diminishing own marginal utilities. On the spending line the derivative vanishes at

    x = [C−m+ln((8−2p)/(p−1))]/(7−p),     1<p<4.

Clip this expression to [0,m/p]. Strict concavity proves global optimality. With C=38 and m=18 the two interior choices rise from about 4.277 to 5. With C=20 they fall from about 0.677 to 0.5. In both cases at interior points extra money reduces x, since its income derivative is −1/(7−p). Such a good is called inferior over that range. Inferiority does not guarantee a price reversal. Diminishing marginal utility does not prevent one. Even the curvature of a score can change when one represents the same positive product ranking by log x+log y or by (xy)².

## 3. A different comparison gives a general law

Suppose a buyer must achieve a given living standard as cheaply as possible. Let S be the same set of acceptable baskets at both prices. It might be all baskets scoring at least u. Write P·a for the total cost of quantities a at prices P. Let a minimize old cost and b minimize new cost. They may be any minimizers. By comparing each against the other,

    P·a ≤ P·b     and     Q·b ≤ Q·a.
    Therefore (Q−P)·(b−a) ≤ 0.

If only price k increases, divide by its positive change to obtain bₖ≤aₖ. This is the weak compensated or Hicksian law. The argument needs the cross comparisons. It needs no derivatives, convexity, divisibility, interiority, unique choices or complete preference ranking. It presumes solutions when stated for minimizers. Existence is a separate question.

Equality occurs precisely when both cost comparisons tie, so each chosen basket minimizes at both prices. Indeed both nonnegative cost advantages must vanish when their sum vanishes. At a target of one matched pair requiring x,y≥1, the unique cheapest basket is always (1,1) at positive prices. Even uniqueness cannot force strict decline. If several prices change the dot product alone cannot order one component.

A second protection rule, Slutsky compensation, gives enough cash to buy the old basket a at the new prices and allows another choice c. Suppose the old basket was cheapest at old prices for reaching its score. Because c can reach that score, P·c≥P·a and Q·c≤Q·a. Thus cₖ≤aₖ. Old budget maximization under local nonsatiation supplies old cost minimality. If an equally good basket had slack, a nearby preferred one would have been affordable. Alternatively a distinct-choice weak axiom and exhausted budgets give the comparison directly.

## 4. Going back to what the buyer can actually spend

Call the old quantity a, the final fixed-money quantity b and a protected quantity c, now scalar. Then

    b−a = (c−a) + (b−c).

The first term describes substitution after protection. The second describes withdrawing the extra resources. The total is weakly negative exactly when b−c≤a−c, and strictly negative when the corresponding inequality is strict. The identity alone gives neither sign.

With protected money n≥m and a compatible choice c=X(q,n), weak normality means buying no less with more money. It suffices that X(q,m)≤X(q,n) at these two endpoints. Combined with c≤a this gives b≤a. A strict step suffices for strict decline. A rise requires the resource effect to exceed the entire substitution loss. In the product example at 2→3 the old score is 40.5. Hicks protection requires 2√(3×40.5)≈22.045 and buys 3.674 units of x. Slutsky protection requires 22.5 and buys 3.75. The ordinary choice is 3. In the staple example both protections give 4 at money 22. Withdrawing four raises x to 5.

Where choices are compatible and differentiable, let e(p,u) denote least expenditure and h(p,u)=X(p,e(p,u)). Comparing old and neighboring costs bounds the expenditure difference quotient between their protected quantities. Continuity gives eₚ=h. Differentiate at the initial target to obtain Xₚ=hₚ−XXₘ. The substitution derivative is nonpositive. For the smooth C=38 example at 3 it is −3/8 and the resource term is +5/4. A local derivative differs from a finite response. Elasticity pXₚ/X requires a positive quantity and a derivative. A plateau can give zero and a threshold can leave it undefined.

A separate sufficient condition applies when the alternatives compete on net value v(x)−px. Optimality gives v(a)−pa≥v(b)−pb and v(b)−qb≥v(a)−qa. Adding gives b≤a. This works for discrete quantities and arbitrary ties if both comparisons apply. There is no need for a smooth utility or an income derivative.

Welfare deserves its own calculation. For xy the minimum expenditure to reach u is 2√(pu). At the example prices the loss valued at new prices is √486−18≈4.045. Valued at old prices it is 18−√216≈3.303. The area under ordinary demand is 9 ln(1.5)≈3.649. These are different money measures. Buying more of the staple while losing welfare is entirely consistent.

## 5. What observed choices reveal

A chosen basket reveals that it ranks at least as high as affordable alternatives under stable optimization. At the two staple budgets the costs of the two chosen baskets are respectively (18,13) and (22,18). Initially the buyer can afford either. Later the old basket is beyond reach. There is no mutual affordability of different choices (WARP), no cycle through distinct baskets (SARP) and no path with a strictly affordable reverse (GARP). Revealed consistency permits an upward ordinary response.

For finite exhausted linear budgets at positive prices, [Afriat’s theorem](https://www.revealedpreferences.org/assets/articles/RevPref.pdf#page=5) gives rationalizability under local nonsatiation exactly when GARP holds. This is an existence test. Another score fitting both observations is the minimum of 1+0.1(2x+y−18) and 0.5(3x+y−18). At each budget its corresponding term bounds the score from above, and the observed choice attains the bound. It permits ties. At price 2.5 and money 18 it uniquely predicts 10/3, while the original staple ranking predicts 40/9. A new budget can distinguish these predictions. Observed fit alone cannot establish the decision process.

## 6. Evidence and causal interpretation

[Jensen and Miller’s randomized subsidies](https://www.povertyactionlab.org/media/file-research-paper/giffen-behavior-and-subsistence-consumption#page=13) varied effective staple prices among very poor households in China. In Hunan, Table 3 reports a rice elasticity of +0.466 (standard error 0.159) for the controlled subgroup obtaining at most 80% of initial calories from the staple. The full controlled estimate +0.235 (0.140) is less precise. Wheat evidence in Gansu is weaker. This supports a positive average response in a particular setting. Dietary recall, substitution opportunities, voucher rules and subgroup choice matter. The study tests consumption under a subsidy, without observing each household’s ranking.

[Randomized Japanese peak electricity pricing](https://www.nber.org/papers/w20910) reduced peak use. A [gasoline meta-analysis](https://doi.org/10.1016/j.eneco.2011.09.003) estimates adjusted average elasticities around −0.09 in the short run and −0.31 in the long run. [Canadian petrol estimates](https://academic.oup.com/ectj/article/25/3/576/6572833) vary even in sign with the estimation method. In a [real-goods experiment](https://doi.org/10.1023/A:1026266122863), 29% failed the finite revealed-preference test. These sources give reasons to expect a decline in some settings, to test exceptions and to question exact optimization as a universal behavioral account. They do not estimate the proportion of all buyers with a negative response.

A change in a visible price may alter perceived quality or status. An expected resale increase can make buying worthwhile. With use falling from 4.5 to 3, storing two extra units can still raise current orders to 5 if finance permits. An existing subscription may renew automatically. A firm may economize on an input at fixed output but increase scale. Such changes require information, contracts and timing in the model. They are separate from the fixed-ranking staple result.

Observed prices and sales can rise together even with falling demand at fixed conditions. Suppose at trial price z demand is 6+2s−z and supply 6+z, where s indexes market conditions. Clearing gives price s and sales 6+s. The intercept could move because of income, expectations or perceived quality. To isolate an own-price effect, vary effective price independently, hold the offered product constant, record rejected orders and purchases over time, and measure other resources. Independently randomized transfers would help separate resource effects. A causal claim needs an intervention and evidence of what else it changed.

## 7. From a household to a market

Summing weak inequalities for the same finite set of buyers preserves weak order. A strict component with the rest weak suffices for a strict total. Two copies of the staple buyer instead move from 8 to 10. Even if each fixed-income schedule falls, changing who has the income matters. With spending shares 0.9 and 0.1, redistribute incomes from (2,18) to (18,2) as price goes from 2 to 3. Total income stays 20. Total x goes from 1.8 to 82/15. The actual comparison involves different budgets.

Investigation 001 asks the reverse question about a shift toward higher demand. With excess demand positive at the old price and every lower price, any new clearing price must be higher. A weakly falling new schedule and weakly rising offers can justify this gap condition. Now let the constant 38 in the staple score become 39. On [2,3] the old and new schedules are 20/(7−p) and 21/(7−p), both feasible by the same crossing proof. At a fixed offer of five units, the unique clearing price falls from 3 to 14/5 despite a strict increase in demand at every price. Demand order matters. Neither calculation tells us which prices trading will reach. In the update p′=p+k(14−2p), the unique root is 7 but k=1 sends 5 to 9 and back. Convergence here requires |1−2k|<1 for arbitrary initial deviations.

## 8. Verification and limitations

The [audited Formal Economics commit](https://github.com/formal-economics/formal-economics/tree/0747db1a64949b3b1d744fa76eb46898fca7d518) supplies the consumer and dual definitions. Lecture 5 compares compensated choices under exhaustion and a weak axiom. Lecture 6 compares least expenses for a fixed reference. Some elasticity exercises explicitly assume a downward schedule. We inspected 224 declarations across 52 imports. Six carried a placeholder dependency and were excluded as proof evidence. None of the 26 investigation results or four focal upstream checks had such a dependency. All 21 earlier checks passed again. Lean verifies deductions under exact binders. It does not test whether a real household meets them.

A separate rational vertex solver verifies the piecewise-linear optima. Derivative bisection and numerical differences check the smooth examples. Python and JavaScript agree on 2,418 reference cases across 11 interactive experiments. These finite checks support implementations. The proofs determine which conclusions cover continuous ranges. No household microdata were re-estimated.

## Final conclusion

### Original proposition

An increase in the price of a good causes a decrease in the quantity demanded of that good.

### Semantic interpretation

Ordinary individual demand holds the available money fixed. Compensated demand either minimizes cost for a common standard or restores access to the original basket. Market demand combines specified buyers’ plans. Actual purchases are fulfilled transactions shaped by availability, beliefs, institutions and time. The unqualified sentence leaves all these choices ambiguous.

### Verdict

| Reading | Verdict and reason |
|---|---|
| Strict or weak ordinary necessity, even with fixed cash | False. The staple example reverses both. |
| A decline is possible | True. The product buyer gives a strict decline. |
| Compensated weak decline | Conditionally true for common-target minimizers or a valid rebuy comparison. |
| Compensated strict decline | False generally. Fixed proportions allow equality. |
| Restricted ordinary or market law | Conditionally true under the bounds below. |
| Negative elasticity everywhere | False. It can be positive, zero or undefined. |
| Typical purchases or a negative mean | Negative averages empirically supported in specific settings. Universal necessity unsupported and general frequency unresolved. |
| Observed price and sales as proof of causation | Semantically incomplete and empirically unidentified without a design. |

### Mathematically defensible formulations

For any two cross-cost-minimizing choices on a common set, (Q−P)·(b−a)≤0. With only one price higher, its quantity weakly falls, strictly exactly when the two choices are not both optimal at both prices. A rebuy-budget choice attaining the old score obeys weak order if the old basket was cheapest for that score. Ordinary demand falls weakly exactly when the withdrawal effect is at most the substitution loss, strictly when smaller. Endpoint normality suffices given protected order. Two net-benefit cross comparisons independently suffice. A fixed sum preserves termwise order.

### Rationality and consumer choice

Optimization, consistent preferences, revealed preference, a shrinking budget and diminishing marginal utility do not jointly guarantee downward ordinary demand. Substitution under protection can be outweighed by the resource effect.

### Formal verification status

Lean checked the budget, exact ordinary examples, interval reversal, protected comparisons, equality criterion, conditional cash order, pairwise consistency and summation. Numerical and rational checks support the examples. Smooth calculus, the general revealed-preference equivalence and empirical identification stand outside these Lean proofs. The unrestricted ordinary proof fails. An earlier one-sided strictness attempt failed and was replaced by the mutual-optimality criterion.

### Counterexamples

The staple retains stable optimization and fixed cash while dropping normality. Its smooth counterpart retains strict concavity. Neither undermines protection. Capped or indivisible demand defeats strict ordinary decline while allowing weak order. Matched minima defeat strict protected decline even with uniqueness. Redistribution drops fixed individual resources. Signals and speculative examples change other inputs.

### Empirical status

Negative energy responses and a positive staple response are documented under different interventions. The fraction of exceptions, long-run transferability and individual causal signs remain open.

### Economic significance

A budget limits possibilities. A ranking and an institution select among them. A fitted utility can organize observations without identifying why people act. Downward demand can be a useful restriction when defended independently for the market and horizon.

### Causal significance

The proofs are mathematical comparative statics. With invariant decision rules they describe model interventions. Storage and adjustment require additional dated mechanisms. Random assignment supports specific treatment effects, subject to implementation and measurement.

### Implications for Investigation 001

Its conditional theorems remain valid. A downward market schedule or an ordered gap needs separate justification. An optimizing buyer can generate the reverse slope and a lower clearing price after a demand increase.

### What is now established

The affordable ceiling, compensated quantity and fixed-money choice are three different objects. Only the first two have the general orders proved here under their stated conditions. The ordinary comparison additionally needs control over income effects or another sufficient behavioral restriction.

### What remains unknown

Open questions include effective price measurement, sharp bounds with ties, stable prediction under new conditions, institutional constraints, separate measurement of substitution and income effects, and the distribution of causal responses.

### Dependencies and subsequent investigations

003 must investigate marginal cost and supply. 004 must test aggregation with changing ownership, income distribution, participation and other prices. 005 must supply a price adjustment process and stability conditions. Wage, credit and macroeconomic feedback in 006–010 can change purchasing opportunities. None is resolved by the compensated theorem.
