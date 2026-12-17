# Economic Questions and Answers

An independent, cumulative investigation of economic propositions through semantic analysis, mathematical reasoning, formal verification, empirical evidence, and critical examination of competing economic theories.

Our objective is to establish what we know, how we know it, under what conditions it is true, and what remains unresolved.

## 001 · Does an increase in demand necessarily raise prices?

**No.** Even when buyers want more at every available price, a seller can earn the most by raising the price, keeping it unchanged, or cutting it. What matters is how much extra demand appears at each price and how the market sets prices.

### One seller, three outcomes

Suppose a seller can charge any price `p` from 2 to 9, pays 2 per unit, and can fill every order. Initially, buyers want `12 − p` units, and the most profitable price is **7**. Each row changes only the demand schedule from that same starting point.

| How demand increases | Units buyers want at price `p` | Most profitable price |
|---|---|---:|
| Two extra units at every price | `14 − p` | 8.00 |
| Twice as many units at every price | `24 − 2p` | 7.00 |
| Larger gains at lower prices | `22 − 2p` | 6.50 |

In the last case, keeping the price at 7 earns 40 in profit on eight sales. Cutting it to 6.50 earns **40.50** on nine sales. The extra sale more than covers the smaller margin. [Lean verified](investigations/001-demand-and-price/verification/lean/README.md) that each price in the table beats every other permitted price.

### When must the price rise?

A **clearing price** is one at which buyers and sellers agree on quantity. If buyers want more than sellers offer at the old price and at every lower price, any new clearing price must be higher. That result leaves open whether sellers ever reach it. In one [adjustment model](investigations/001-demand-and-price/audits/mathematical-audit.md), the only clearing price is 7, yet quotes alternate between 5 and 9 indefinitely.

The [empirical review](investigations/001-demand-and-price/audits/empirical-audit.md) found higher average hotel rates around Indianapolis conventions and lower average grocery prices during seasonal demand peaks at a Chicago chain. These studies leave open how often a demand increase alone raises prices across markets.

[Executive summary](investigations/001-demand-and-price/executive-summary.md) · [Full investigation](investigations/001-demand-and-price/001-demand-and-price.md) · [Open questions](investigations/001-demand-and-price/unresolved-questions.md)

To try the **nine interactive experiments**, [download the investigation ZIP](investigations/001-demand-and-price.zip?raw=true), extract it, and open `website/index.html` in a browser. Experiment E lets you reproduce all three pricing outcomes above.

## 002 · Does a higher price necessarily reduce the quantity demanded?

**No.** Suppose you have 18 to spend on two foods. When the price of the first food rises from 2 to 3, the most you can afford falls from nine units to six. If you were buying four, you can still buy five. Why would you want to?

### One price increase, three outcomes

Each buyer has 18 to spend. The second food always costs 1 per unit. The buyers have different priorities, and each keeps the same priorities when the price changes.

| What the buyer values | First food at price 2 | First food at price 3 | Second food before → after |
|---|---:|---:|---:|
| A mix that leads to equal spending on both foods | 4.5 | 3 | 9 → 9 |
| Up to two units of the first food, then more of the second | 2 | 2 | 14 → 12 |
| Enough of a staple to make up for lost variety | 4 | 5 | 10 → 3 |

The last buyer spends 7 more on the staple and gives up seven units of the other food. This is **Giffen behavior**. [Lean verified](investigations/002-price-and-quantity-demanded/verification/lean/README.md) that for this buyer, every price increase within the range from 2 to 3 raises the uniquely optimal quantity of the staple.

### When can we rule out buying more?

Suppose the buyer wants the cheapest way to maintain the same living standard. If only one price rises, any new least-cost basket contains **no more** of that good than any old least-cost basket. In the staple example, giving the buyer 4 extra restores the original basket. With only 18 to spend, the buyer switches to more staple and less variety.

The [empirical review](investigations/002-price-and-quantity-demanded/audits/empirical-audit.md) found evidence of a positive price response for rice among a subgroup of low-income households in China. Higher peak electricity prices reduced peak use in a Japanese experiment. How common each response is across households and goods remains open.

[Executive summary](investigations/002-price-and-quantity-demanded/executive-summary.md) · [Full investigation](investigations/002-price-and-quantity-demanded/002-price-and-quantity-demanded.md) · [Implications for 001](investigations/002-price-and-quantity-demanded/investigation-001-implications.md) · [Open questions](investigations/002-price-and-quantity-demanded/unresolved-questions.md)

To try the **11 interactive experiments**, [download the investigation ZIP](investigations/002-price-and-quantity-demanded.zip?raw=true), extract it, and open `website/index.html` in a browser. Experiment F lets you reproduce the staple example and see how the result changes with income.
