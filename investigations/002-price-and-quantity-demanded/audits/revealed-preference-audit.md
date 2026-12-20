# What choices can reveal

Record price vector Pᵢ, income mᵢ and exhausted basket zᵢ for each observation of one decision maker. Draw i→j when Pᵢ·zⱼ≤mᵢ. The observed choice wins against that available rival. Mark strict affordability when the inequality is strict. Under local nonsatiation, an interior rival can be improved within budget, so the chosen basket must rank strictly above it.

* WARP here uses the strong pairwise convention for a single choice. Distinct chosen baskets cannot be mutually affordable. A version allowing exact ties under weak optimality gives a different test.
* SARP excludes cycles through distinct baskets, using the transitive closure of those arrows. Duplicate bundles represent the same outcome.
* GARP excludes a weak path i→…→j with strict affordability of i at j. It permits cycles made entirely of boundary ties. Two different choices on an identical exhausted budget can satisfy GARP and fail the other tests.

## A rational rise

At prices (2,1) and (3,1), money 18, observe A=(4,10) and B=(5,3). Cost rows are (18,13) and (22,18). A reveals strict preference over B. The old choice is missing from the second budget. No return path exists. All three tests pass and the first component rises. The same argument holds for the interior interval example. With fixed cash, any earlier positive-x basket becomes unaffordable later. A later basket with positive x is strictly affordable earlier. Such one-direction variation alone provides little power to reject a ranking.

With the rebuy budget 22 the old basket is available. If a distinct compensated choice were affordable initially, WARP would fail. Its old cost must exceed 18. Subtract old from new costs and obtain strictly less than four units. Reselecting A gives equality. This explains exactly which missing comparison compensation restores. Under weak maximization with ties, old expense minimality at the old score suffices for a weak conclusion.

## Existence versus prediction

For finite observations of nonnegative bundles at positive linear prices with expenditure as budget, [Afriat’s theorem as presented by Cherchye et al., theorem 1](https://www.revealedpreferences.org/assets/articles/RevPref.pdf#page=5) connects GARP, rationalization under local nonsatiation and numbers uᵢ and λᵢ>0 satisfying

    uⱼ ≤ uᵢ + λᵢ Pᵢ·(zⱼ−zᵢ)   for every i,j.

Taking the minimum of these affine upper bounds as a function of the rival gives a continuous increasing concave score. The inequalities give the prescribed values at observations. On budget i the ith plane bounds the score by uᵢ. This proves the construction direction. The general existence direction is cited, outside our Lean scope.

Take u=(1,0), λ=(0.1,0.5). Cross bounds are 0≤0.5 and 1≤2. Thus V=min(1+0.1(2x+y−18),0.5(3x+y−18)) fits both observations with possible ties. So does the staple score, with unique optima. At p=2.5,m=18, V on the frontier is min(1−0.05x,0.25x), maximized uniquely at 10/3. The staple instead picks 40/9. These rankings differ in substantive implications, beyond a rescaling. Both predictions were checked by enumerating feasible vertices. The exercise identifies a useful held-out budget. Observing it could separate these two specifications without identifying a unique utility function.

## Testing practice

In experiment H set visit two to (6,0) and visit three to (0,8) at (1,1) and cash 8. The cross costs are 8<18 and 6<8. Both strict arrows cannot coexist under the model. The browser finds paths by transitive closure. Python independently enumerates simple cycles for all 1,960 possible three-visit choices. Equal-cost ties are exact integers. The original pair alone is checked in Lean. These tests concern budgets, distinct from the arbitrary-menu conditions in [Lecture 3](repository-audit.md).

A failure jointly tests stability, measured prices, all effective constraints, product identity and optimization. Recheck fees, coupons, rationing, timing, shared budgets, unmeasured goods and recording error. A pass depends on budget overlap. Compare random feasible choices under the same design, quantify slack needed to eliminate violations, repeat with incentives and hold out intersecting budgets. Otherwise a low rejection rate may reflect low power. A deterministic search rule can also select a rationalizable sequence. A utility representation of those choices cannot on its own identify cognition or the causal effect of a new price signal.
