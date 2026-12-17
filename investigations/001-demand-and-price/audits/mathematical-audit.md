# Mathematical audit · 001

All numbers are constructed. Unless specified, prices and quantities are real, nonnegative, for one homogeneous item per period. A comparison uses the same units and price domain in both states. Letters A–I match the [laboratory](../website/index.html). [Exact checks](../verification/python/check.py) supplement the proofs. [Lean](../verification/lean/Price.lean) names appear inline.

## A · How far can the clearing proof go?

Write a for an old clearing price, b for any new one, Dᵢ for desired purchases and Sᵢ for offers. Single-valued clearing means Dᵢ(p)=Sᵢ(p). Let Eᵢ=Dᵢ−Sᵢ. Existence of the two selected states is a premise. With continuous real schedules on a closed interval, opposite weak endpoint signs give existence by the intermediate value theorem. Strict decrease of E gives at most one root. Neither fact gives dynamics.

**Exact criterion.** For any clearing predicate C and fixed a, all new clearing prices exceed a iff there is no p≤a satisfying C. Replace ≤ by < for a weak order. This logical equivalence (exactTest for strict) is empty of behavioral content and vacuous without a new price. A useful sufficient test is E₁(a)>0 and E₁(p)≥E₁(a) for every p<a. This one-sided comparison alone rules out every lower root and equality. Antitone E₁ suffices (gap). One can even allow fluctuations provided E₁ stays positive there. If E₁ is continuous on an interval and positive at a, absence of lower roots also requires positivity throughout that lower interval, by intermediate values. Without continuity one could jump across zero.

**Two separate routes.** D₁(a)>D₀(a)=S₀(a)≥S₁(a), D₁ nonincreasing and S₁ nondecreasing suffice. For b≤a one obtains D₁(b)≥D₁(a)>S₁(a)≥S₁(b), impossible (localShift). More generally ΔD(a)>ΔS(a) gives the gap even if offers expand. Alternatively if D₀(b)<S₀(b), old schedules ordered in the usual directions alone give b>a (atNew). Indeed b≤a implies D₀(b)≥D₀(a)=S₀(a)≥S₀(b). A strict demand increase at b and fixed supply there give this old deficit. This second route works even if new demand bends back. With a strict shift everywhere one can therefore use either state's slopes.

**Weak shifts.** E₁(a)≥0 and strictly decreasing E₁ imply b≥a. Strict supply with weakly falling demand is one case (weakPrice), as is strict demand decline with weak supply. For merely nonincreasing E₁, equality at a permits a plateau of roots below it. If E₁≥E₀ pointwise, both are nonincreasing and both have least and greatest roots, each corresponding extreme moves weakly up. A new root strictly below the old minimum would have E₀>0 there. At the old maximum, E₁≥0. Either it is a new root or every new root lies higher. Arbitrary selections can reverse on overlapping plateaus. Endpoints need not exist on open domains.

**Quantity.** Unchanged monotone S implies S(b)≥S(a) (quantity), strictly iff it actually rises across the pair. For S=5, D changes from 10−p to 14−p and prices from 5 to 9 with no extra units. If supply changes, S₁(b) can even fall. On [0,10], S₀=p, S₁=max(0,p−6) give (5,5) then (10,4). Check D₁=14−p. Strictly higher prices require neither more sales nor increasing marginal costs.

**Example.** On [0,10], D₀=10−p, D₁=14−p, S=p yield (5,5) and (7,7) (conventional). More generally max(0,A−p)=mp has the unique solution A/(1+m) for A,m positive. If m=0 any p≥A clears at zero trade. The site selects A explicitly. The magnitude 1/(1+m) is model specific.

## B · A horizontal offer and relations

At unit cost 4, capacity 12 and no fixed cost, maximize (p−4)q for 0≤q≤12. Optimal supply is {0} below 4, [0,12] at 4 and {12} above. This is a relation. Plotting price against quantity gives a horizontal segment, quite different from setting S(p) constant. Both A demands clear at 4 with quantities 6 and 10. For p<4 demand is positive, for p>4 it is below capacity. The price is unique. Lean horizontal checks the strict shift, memberships and zero margin. The sign argument checks the entire correspondence. At a posted quote with production to order, y=min(n,K) and cost cy give the same sales when capacity suffices even without seller indifference.

For general sets D(p), S(p), clearing means nonempty intersection. Suppose at distinct prices every higher-price demand is ≤ every lower-price demand, with the reverse order for supply. If some x∈D₁(a) exceeds some y∈S₁(a), a clearing z at b<a would give x≤z≤y. Thus b≥a (relationPrice). Strict order follows if also D₁(a)∩S₁(a)=∅ (relationStrict). That disjointness is necessary for strict order of **all** roots. The example shows why merely one high order is insufficient. The same failure can occur on the demand side with S=p, D₀(2)={2}, D₁(2)={2,3}. Distinguish a larger maximum from every selection rising. Genuine set-valued strict example on ticks 1,2 has old D={1} at both ticks, new D(1)={2,3}, D(2)={2}, S=p. Both conditions hold and the price doubles.

For a price-taking producer with a fixed feasible set and fixed cost function, optimal x at p and y at r>p give px−C(x)≥py−C(y) and ry−C(y)≥rx−C(x). Add to get (r−p)(y−x)≥0 (producer). No convexity or unique maximizer needed. This rules out a declining one-output supply selection from that problem.

## C · Capacity, rationing and delays

At quote 4, 14 orders, capacity 8 and two opening units, sell 10, end with zero and leave four unfilled. The old six orders would have left both units untouched. With orders n, inventory I and output min(K,n), sales=min(n,K+I), closing I′=I+output−sales. Orders may lapse, be rationed by priority or enter a queue. With backlogging replace n by new orders plus last backlog and carry the residual forward. At eight units per day a continuing 14 orders add six per day once stock is gone. No finite stationary queue then. With D(x)=max(0,n+4−x) and 10 available, an auction clears at 8. A seller quoting 6 would still have two unmet orders. Clearing is unnecessary for a rise and necessary to use the clearing proof about actual quotes.

## D · Cost, scale and falling prices

For q>0 average cost AC=C/q and marginal cost MC=C′. In the lab C=F+6q+rq²/10 on [0,12]. At F=36,r=0 doubling q from 6 to 12 cuts AC from 12 to 9 with MC fixed at 6. A rule AC+2 cuts price from 14 to 11. This is production to given orders. To make it simultaneous, let inverse demand be A−q and retain P=8+36/q on [6,12]. At A=20 equality gives (q−6)²=0. At A=23 it gives (q−3)(q−12)=0, leaving only 12 in range. New quantity demanded rises by 3 at every price on [8,16]. These are cost-rule fixed points, with no asserted attraction. For partial adjustment of q to demand at the quote, the map A−8−36/q has derivative 36/q², hence local attraction at 12 from below and a borderline derivative at 6. At 6 the change is −(q−6)²/q, so feasible starting values above 6 approach 6 if A=20 (the map is increasing and bounded below by 6).

Declining MC can have a different origin. C=10q−q² on [0,5] gives MC=10−2q and convex profit. The maximum is at an endpoint. At p=6, equating price to MC gives q=2 with profit −4 versus 0 and 5 at endpoints. Increasing returns in a one-input technology q=L² with wage w>0 give C=w√q and decreasing MC for q>0. With unlimited scale and positive output price, profits are unbounded. Neither case yields an ordinary downward-sloping competitive supply curve.

**Separate clearing counterexample.** On [2,8], S=16−2p, D₀=10−p, D₁=12−p give unique (6,4) then (4,8) (descending). Supply falls faster than demand. E₁=p−4, so p′=p+kE₁ amplifies any deviation by 1+k for k>0. Treat this as a declining offer relation or industry coordination rule, outside the fixed-technology maximization proof above. Bulk input discounts can bend costs at thresholds. Learning, shared suppliers, new technology and entry can instead move the whole industry relationship over time. No frequency is inferred.

## E · Global seller optimization

For prices in [2,9], orders D=A−Bp positive, revenue pD, total cost cD and profit π=(p−c)D. The seller can fill all orders. For B>0,

    4Bπ = (A−Bc)² − (2Bp−A−Bc)².

Thus the closest feasible point to v=(A/B+c)/2 is globally best, uniquely on a closed interval. The lab extends demand by zero when negative. If a positive margin and positive demand can coexist, take the clipped vertex. Otherwise compare zero trade and loss-making endpoints. With its slider bounds, a nonpositive maximum always allows zero trade at 9. The gain in demand is piecewise linear, so its minimum occurs at an endpoint or the new choke price where demand vanishes.

| Schedule at c=2 | Minimum gain over baseline | Best price | Sales | Revenue | Cost | Profit |
|---|---:|---:|---:|---:|---:|---:|
| 12−p | 0 | 7 | 5 | 35 | 10 | 25 |
| 14−p | 2 | 8 | 6 | 48 | 12 | 36 |
| 24−2p | 3 | 7 | 10 | 70 | 20 | 50 |
| 22−2p | 1 | 6.5 | 9 | 58.5 | 18 | 40.5 |

These are three alternatives to the same baseline (profitIdentity, linearBest, allSigns). Doubling demand doubles the objective. An additive gain raises the relative payoff of high prices. In the last case the gain is 10−p, largest at low prices. Absolute point elasticity Bp/(A−Bp) at 7 rises from 7/5 to 14/8. Raising c to 4 in that last schedule gives 7.5, reversing the comparison. The domain matters. These linear demands need not be strictly ordered above 9.

**Beyond lines.** Add (9−p)²/10+0.1 to baseline demand. Demand stays positive and strictly decreasing but convex. New profit derivative is 14−2p+[(9−p)(13−3p)+1]/10, positive at 6 and negative at 7. Second derivative −2+(6p−40)/10 stays negative throughout. The unique maximizer lies strictly between 6 and 7. For an unbounded alternative take p≥2, D₀=exp(−p/5) and D₁=D₀+exp(−p/2). The original peak is 7 and the added component peaks at 4, by derivative signs of (p−2)exp(−p/t). The sum increases below 4 and decreases above 7, with negative derivative at 7 and positive at 4. Every global peak lies strictly inside (4,7). Thus truncation is inessential.

**Ticks and ties.** On integer prices 2 through 9, 22−2p ties at 6 and 7. On {6,7}, switching from baseline to 23−2.2p uniquely moves 7 to 6 despite a positive gain even throughout [2,9]. On {4,6,8} baseline and its double both tie at 6 and 8. An arbitrary selection can fall. Capping the parallel case at 6 gives a boundary maximum there.

**Order condition.** Let f,g be old and new profits on the same ordered menu, a,b any global maximizers respectively. If g−f strictly increases, b<a contradicts g(b)≥g(a) and f(a)≥f(b) (profitOrder). With weak increase, choose the greatest new maximizer (weakID). Even a strict difference can leave the same winner when its old lead is large. For strict movement under this weak price guarantee one must also rule out a staying optimal, e.g. exhibit r>a with g(r)>g(a). A still weaker comparison only needs g(p)<g(a) for each p<a or a single-crossing ranking with appropriate tie selection. Increasing differences is sufficient, unnecessary for a particular pair. For profits (1,2,3) and (3,3,4) at ticks 1,2,3 the winner stays 3 despite falling increments. On positive margins a nondecreasing demand ratio D₁/D₀ preserves a higher price's advantage by multiplication. See the upstream log condition. The lower-price example violates it. Concavity of profit controls within-state optimization alone.

## F–G · Administration and time

For quote c+m, the change is Δc+Δm. Starting at (4,2), independently choose c in {3,4,5} and m in {1,2,3}. The nine prices by row are (4,5,6), (5,6,7), (6,7,8). Offsetting changes mask cost movements. A proportional markup instead gives (1+μ)c. With locked quotes no immediate response is required.

A’s new price iteration p′=p+k(14−2p) gives pₜ=7−2(1−2k)ᵗ from 5 (adjustment and induction). For 0<k<1 convergence follows from geometric decay. Above 1/2 it oscillates, at 1 it cycles between 5 and 9 (cycle), at 0 it never moves, above 1 oscillations grow until the linear specification becomes infeasible. A waiting rule can hold p=5 for L periods before starting the same iteration. Price stability requires assumptions beyond a unique clearing price.

At fixed 5 with demand 9 a separate plant produces yₜ=9−4/2ᵗ. Cumulative shortfall through period t is 8(1−2⁻⁽ᵗ⁺¹⁾). Opening stock offsets that much before unmet orders arise. Replacing half-gap adjustment by y′=y+2(9−y) gives alternating 5 and 13, so an initially empty warehouse alternates depletion and replenishment after the first shortfall. A permanent output of 10 accumulates one per day. An illustrative labor plan for nine units is five workers at one unit per shift plus four extra shifts, then nine workers at one shift once hired. Under a financing limit on shifts even this is infeasible. To model investment let K′=K+λ max(0,9−K), 0≤λ≤1, with y=min(9,K). From K=5 the gap is 4(1−λ)ᵗ. This assumes finance, labor and equipment are available. If capacity expands offers from p to p+h after A’s shock, b=(14−h)/2 for 0≤h≤14. Against a=5, h=4 offsets the shock and h=6 lowers price to 4 (movingSupply). An induced rule h=1.5ΔA generates that last case.

## H–I · Selection and observational equivalence

See the [premise tests](logical-audit.md) for H. For I set 0≤h≤3. Clearing D=10+2h−p against S=p gives p=q=5+h. Alternatively quote 5+h and supply up to 5+h with unchanged D=18−p. Then 8−2h orders go unfilled, strictly positive throughout. Identical observations of (price, sales) coexist with a shift of 2h and with none. Order records, denied transactions or independent cost variation could break the equivalence. The construction proves failure of identification from the two observables alone.
