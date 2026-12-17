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
