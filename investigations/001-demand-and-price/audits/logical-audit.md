# Which premises do the work?

For the old-price proof, separate an observation (extra desired units at the old price), a restriction on alternatives (the new gap cannot shrink at lower prices), and a selection rule (the new price clears). The old clearing equality translates the observation into excess orders only when supply there has not caught up. Assuming “every shortage raises the quote” would build a behavioral answer into the premises. Assuming the new crossing lies to the right would restate the answer.

## Removing one condition

Sequences below give quantities at successive integer price ticks starting at 1. Comparisons are checked in [Python](../verification/python/check.py) or [Lean](../verification/lean/Price.lean). A failed guarantee means there exists an exception in the enlarged class. It does not imply that every successful instance requires that assumption.

| Change | Result and limit |
|---|---|
| Allow a gain somewhere instead of at the old price | S=p, demand (3,2,1) to (4,2,1). Both clear at 2. Strictness fails. |
| Drop new-demand monotonicity while keeping a local gain | S=p on five ticks, old (5,4,3,2,1), new (2,2,4,4,3). Old 3, new 2 or 4. The shift is local. With strict gains everywhere and old demand falling the dual proof survives. |
| Drop both demand shape restrictions but keep strict global gain | S=p, D₀=2p−3, D₁=2p−2 on [2,4]. Unique prices fall 3 to 2. Both demand curves rise, so this tests logic, without evidence of prevalence. |
| Drop supply order | S=(3,2,1), constant demand 2 to 3. Price 2 to 1. Section D adds strictly decreasing demand. |
| Replace both slope restrictions | S=(1,3,5), D₀=(1,2,3), D₁=(2,3,4). New excess falls despite rising demand. Price 1 to 2. Only the gap matters here. |
| Permit a supply shift | S=p becomes p+1 or p+2, constant D moves 2 to 3. Price 2 stays or falls to 1. A smaller expansion still permits a rise. |
| Permit a set of offers at one price | Horizontal segment in B. Strict comparison becomes weak. Disjointness restores strictness. |
| Drop clearing | At fixed 5, orders 5 to 9 face supply 5. Shortage replaces price movement. If the baseline already has slack, extra orders need not create a positive gap. |
| Drop existence | S=p on three ticks, D₀=1 then D₁=4. No new price. This defeats existence, not the conditional order. |
| Drop uniqueness | S=(1,1,2), constant D moves 1 to 2. Every old root precedes the new root. S=(1,2,2), constant D moves 1 to 2 and both new roots exceed the old one. |
| Allow arbitrary selections | On four ticks S=1, D₀=(1,0,1,0), D₁=(2,1,2,1). Root sets {1,3} and {2,4}. Extreme prices rise yet 3 to 2 is possible. With weak shifts even identical flat schedules can exhibit selection reversals. |
| Drop a fixed feasible menu or tie rule | A new cap below the old optimum can force a lower price. Weak difference order permits a fall between ties on an unchanged menu. |
| Drop increasing differences | All three price signs occur under maximization alone. A concentrated low-price gain defeats monotone pricing. A falling objective increment need not change a winner. |
| Drop stable adjustment | The same two crossings allow convergence, stagnation or cycles. A static proof remains intact. |

If one demands a *guarantee for every possible new single-valued demand schedule* with weakly decreasing shape and a strict gap at a, a sharper local restriction on S is available. For fixed S and a, every lower p must have S(p)≤S(a). Otherwise constant new demand S(p) clears at that lower p while exceeding S(a) at a. Conversely the one-sided restriction suffices by the usual chain. This necessity concerns the rich class allowing all such constant demands, under fixed supply and with at least one root. Global monotonicity is stronger. Likewise for fixed D₁, all lower D₁(p)≥D₁(a) is sufficient but needlessly strong if the actual S(p) is much smaller.

## What the theorem leaves free

No differentiability, continuity, expectations, information set, competitive structure, utility or profit objective enters localShift. A discrete grid demonstrates the first two omissions. Flat demand or a vertical quantity limit can work, so strict slopes are dispensable. A fixed technology with costly overtime might explain an offer curve. Technology alone does not keep input prices, rivals or finance fixed. Constant or rising marginal cost alone gives no quote rule. Flexible production allows the fixed-price case. A flexible price allows, but cannot ensure, a rise. The [assumption register](../assumptions-register.md) gives the class and empirical question for each group.
