# The price experiment, worked out

Read the [terms](semantic-audit.md) first. Unless specified otherwise a basket contains real amounts x,y ≥ 0. The first good costs p, the second 1, and the spending limit is m. A positive own-price change compares p to q > p with the same other terms. Use X(p,m) for the first component of an ordinary optimum. For many goods write P·a for the sum of price times amount. A dot product involving changes is an algebraic comparison, with no timing built in.

## 1. Three buyers with 18 to spend

| Ranking, higher is preferred | Price 2 | Price 3 | Change in x |
|---|---|---|---|
| xy | (9/2,9) | (3,9) | −3/2 |
| min(4x,8)+y | (2,14) | (2,12) | 0 |
| min(8x+2y−38,x+y) | (4,10) | (5,3) | +1 |

**Attempt to prove the fall.** With the product ranking and positive m,p, a positive product is attainable and any optimum exhausts cash. On the frontier the product is mx−px² = m²/(4p)−p(x−m/(2p))². The unique solution spends half on each, so the first quantity strictly falls for any price increase. This is a restriction on tastes and opportunities. A nested budget implies that maximum attainable welfare cannot increase. The tempting next step, that each coordinate must then fall, fails below.

**Choosing the same amount.** For the capped benefit ranking the slope on the spending line is 4−p up to two units and −p thereafter. Whenever 0<p<4 and m≥2p the buyer voluntarily chooses exactly two. With indivisible x in {0,1}, benefit 5x+y and m=18, the choice is one at both prices. A subsistence floor x≥2 with x+y and p>1 also gives two if affordable. Here the buyer would economize below two if permitted. An externally assigned x=2 instead removes the choice. If the floor becomes unaffordable there is no feasible plan under that rule.

Perfect complements by themselves do **not** explain a flat ordinary response. With min(x,y) a matched amount t costs at least (p+1)t, so the ordinary optimum is x=y=m/(p+1). At a fixed target t>0 the unique cheapest choice is (t,t) at every positive price. Indivisible matched pairs add plateaus via the integer part of m/(p+1). At m=7, prices 2 and 2.4 both give two pairs.

**A genuine Giffen choice.** Think of x as a cheap staple and y as a more varied food. The two scores value staple-intensive adequacy and variety differently. The worse score determines the ranking. This is a stylized trade-off, with no measured nutritional threshold. Both planes increase strictly in each good, so spending is exhaustive. The minimum of affine planes is continuous and concave. Its upper contours are intersections of half spaces. The ordering is complete, transitive, strictly increasing, locally nonsatiated and convex. Linear segments and a crease preclude strict convexity of preferences and everywhere differentiable utility.

On the spending line, the scores become (8−2p)x+2m−38 and (1−p)x+m. For 1<p<4 the first rises and the second falls. Their lower envelope peaks at the crossing, clipped to [0,m/p]. Thus

    X(p,m) = max(0, min(m/p, (38−m)/(7−p))).

At m=18 these lines are 4x−2 and 18−x at price 2, then 2x−2 and 18−2x at price 3. Their intersections give the table. Utilities fall from 14 to 8. The extra staple comes with **seven fewer units** of the second food. At price 3, raising cash to 22 restores (4,10). Buying less of the staple as resources rise is central to this example. Past the corner where all cash goes to x, the law x=m/p takes over. No claim is made about arbitrarily large prices.

Lean's Best rules out every feasible rival weakly beating the stated point unless identical. Independently, check.py maximizes t under the budget, nonnegativity and t below each plane. A finite maximum exists since the basket triangle is compact. The maximizing face is bounded at that t. It has a vertex and if nonsingleton has at least two. The code enumerates all independent triples of active planes by rational determinants, checks every constraint and counts distinct maximizing vertices. This is stronger than sampling a grid of baskets.

## 2. Does smoothness save the claim?

Consider U = −exp(C−8x−2y) − exp(−x−y) on the whole orthant. Both first derivatives are positive. The Hessian is the negative sum of the outer products of (8,2) and (1,1), each weighted by its positive exponential. Their independence makes it negative definite, so utility is smooth, strictly concave, with strictly diminishing own marginal utilities and strictly convex preferences. This last marginal-utility statement is about this representation. A monotone transformation can change its curvature.

On the frontier, the derivative is (8−2p)exp(C−8x−2y) − (p−1)exp(−x−y). For 1<p<4 its zero is

    X = [C−m + log((8−2p)/(p−1))] / (7−p).

Clip to the feasible interval if necessary. Strict concavity proves global uniqueness. At m=18, C=38 the interior choices are (20+log 4)/5 ≈ 4.27726 and 5. The first is less than 5 since log 4 < 5. At C=20 they are (2+log 4)/5 ≈ 0.67726 and 1/2. Here log 4 > 1/2. Both cases have X_m = −1/(7−p) locally. At p=3 the own derivative [X−1/(4−p)−1/(p−1)]/(7−p) is respectively 7/8 and −1/4. Thus even local inferiority need not mean Giffen behavior. For C=20 on [2,3], X≤(2+log 4)/4<1 while the two reciprocal terms sum to at least 4/3, so demand falls throughout. These analytical results have independent numerical derivative-root checks at the endpoints. They are not Lean proofs.

## 3. Fixed target, arbitrary ties

Let S be the same acceptable set at both prices. Choose any a minimizing P·x on S and any b minimizing Q·x there. Then

    P·a ≤ P·b,    Q·b ≤ Q·a,
    (Q−P)·(b−a) = (Q·b−Q·a)+(P·a−P·b) ≤ 0.

No convexity, continuity, differentiability, uniqueness or even utility representation enters this algebra. Each solution only needs the comparison against the other. A fixed upper contour is one way to ensure common eligibility. For one coordinate k rising alone the left side is a positive number times bₖ−aₖ. Every new minimizing quantity is at most every old one. Several changing prices generally sign only the sum. For any closed cycle of such choices, summing Pᵢ·aᵢ ≤ Pᵢ·aᵢ₊₁ yields the analogous cycle restriction (paper argument).

**When is the fall strict?** Equality occurs exactly when both cross-cost comparisons tie, equivalently each selected basket also minimizes at the other price. A strict gap in either comparison suffices. Unique optima that differ guarantee strictness. Uniqueness alone fails for matched pairs. To force strictness for every selection at two prices the minimizing sets must be disjoint. If they meet one can choose the common basket twice. These scalar results even allow a price-independent nonlinear other cost c(x) added to p times units.

A rejected first proof tested only whether the new choice was cheapest before. At prices 2 and 3 and menu {(1,0),(0,2)}, both cost 2 initially and only (0,2) minimizes later. Selecting (1,0) then (0,2) gives a strict drop despite the new basket also being optimal initially. The [failed log](../verification/logs/rejected-strictness.log) documents the invalid attempt. The final theorem uses mutual optimality.

**Existence is separate.** A finite nonempty menu works. In finite dimensions a nonempty closed S in the nonnegative orthant and strictly positive prices suffice. Truncate costs at that of a feasible point. Each coordinate is bounded by that cost divided by its price, so continuity gives a minimum on a nonempty compact set. An open requirement x>1 need not attain the infimum. With price zero on y, S={xy≥1, x,y≥0} can approach cost zero at price vector (1,0) without attaining it. Strictly convex preferences on a convex orthant with continuous utility, a feasible target and positive prices yield uniqueness. Two distinct minima would give a strictly better midpoint of the same cost. Slightly scaling it down stays acceptable by continuity and saves money. At zero cost only the origin qualifies. These are sufficient conditions.

## 4. Ordinary demand via two kinds of compensation

Let a be an old best basket exhausting m, b the new ordinary choice and c a compensated choice. For each component the finite identity is

    b−a = (c−a) + (b−c).

Adding and subtracting has no sign content. The choice of c determines each term.

* **Slutsky.** Set n=Q·a=m+(q−p)aₖ and maximize at Q,n. The old basket is affordable, so c is weakly preferred to a. With local nonsatiation at c, P·c<m would allow a strictly better affordable improvement at the old prices, impossible. Thus P·c≥m and Q·c≤Q·a. Subtraction gives cₖ≤aₖ. Alternatively unique old optimality and exhaustion suffice, as does the repository's revealed-choice condition with exhaustion. Distinct choices under that condition give strict substitution. Mere weak preference maximization with unresolved ties and slack can fail this step.
* **Hicks.** Fix the old utility u and minimize cost at Q to get c, with cost n=e(Q,u). Under local nonsatiation the old optimum is cheapest for u at P by the same slack argument. Nonnegative quantities imply m≤n≤Q·a. The fixed-target theorem applies. To read c as ordinary demand at Q,n use a valid duality link and compatible selections. Continuous, strictly increasing preferences on the orthant, positive prices and an attained positive-budget target suffice here. Strictly exceeding the old target at the minimum cost would allow a small radial saving. Multiple best baskets require an explicit selection.

If X(q,n)≤X(p,m) and X(q,m)≤X(q,n), then X(q,m)≤X(p,m). A strict step gives a strict conclusion. Nondecrease in income on [m,n] (weak normality at the new prices) is sufficient for the second step. It is stronger than the endpoint comparison needed. If X(q,m)>X(p,m), then n>m and X(q,n)<X(q,m). This finite inferiority between two incomes does not require a negative income derivative at the starting point. With continuity on the interval and differentiability inside, some intermediate derivative is negative. Apply the premises to every pair for a global law.

For xy at m=18, p=2, q=3, the old target is 40.5. Hicks costs 2√(3·40.5) ≈ 22.0454 and gives x=√(40.5/3) ≈ 3.6742. Slutsky costs 22.5 and gives 3.75. The final ordinary x is 3 in both comparisons. For the kinked staple both compensated baskets coincide with the old one, costing 22. The entire +1 is the resource effect.

**Local result.** Suppose compatible single-valued demands are differentiable near the comparison, with differentiable expenditure and h(P,u)=X(P,e(P,u)) in vector notation. The cross-cost bounds squeeze the expenditure derivative between the old and neighboring compensated quantities, giving eₚ=hₖ by continuity. Differentiate holding u fixed, then evaluate at the old optimum.

    ∂Xₖ/∂pₖ = ∂hₖ/∂pₖ − Xₖ ∂Xₖ/∂m.

The first term is nonpositive. A positive derivative requires positive consumption and a negative income derivative large enough in magnitude. At C=38 and p=3 the terms are −3/8 and +5/4. At C=20 they are −3/8 and +1/8. Local strict Giffen behavior implies local inferiority here. The reverse fails. Differentiating the old-basket rule gives the same first-order compensation at the base. A derivative at one point says little about distant prices. A sign throughout a differentiable interval plus endpoint continuity supports a finite conclusion by the mean value theorem.

## 5. Aggregation and clearing

With fixed finite buyers, units and schedules, sum the individual inequalities. One strict component and the rest weak imply a strict total. Two copies of the staple buyer instead go from 8 to 10. A different example keeps total income 20 and gives two buyers Cobb–Douglas rankings x^α y^(1−α) with α=.9,.1. Maximizing α log x+(1−α)log y on the frontier gives x=αm/p by strict concavity. Redistributing incomes from (2,18) to (18,2) as price rises from 2 to 3 takes total x from 1.8 to 82/15. Both fixed-income curves fall. The redistribution changes which curves are summed. See the [economic audit](economic-audit.md) for equilibrium.

For the reported earlier question let D(p)=S(p), E(q)=S(q), E(p)>D(p) and S be nondecreasing. If q≤p would imply E(p)≤E(q), it would imply E(p)≤S(q)≤S(p)=D(p), impossible. This uses only the indicated pair. Remove that condition and let S(t)=t, D(t)=2, E(t)=max(0,2t−1) for nonnegative t. Then p=2, E(2)=3, and q=1 clears, as does 0. With fixed supply and strict excess demand at p, equality q=p is impossible. The lower clearing example makes no equilibrium selection or stability claim.
