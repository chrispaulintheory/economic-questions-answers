# Empirical Evidence Review: Replacing Publicly Held US Treasuries with Money

**Date:** 23 December 2026  
**Companion formal models:** [`BondMoneySwap.lean`](../BondMoneySwap.lean), [`NominalCapacityVsRealLimits.lean`](../NominalCapacityVsRealLimits.lean), [`lean-dynamics/PolicyDelay.lean`](../lean-dynamics/PolicyDelay.lean)  
**Epistemic status:** Working empirical literature review (Layer 7). The Lean models follow from their stated assumptions and are not empirical findings. Every empirical row below states the exact level of source inspection and who checked it.

---

## 1. Claims & Evaluation Criteria

- **Wolfers' claim** *(paraphrased from commentary; exact transcript not directly inspected by Gemini; verified as a fair paraphrase by Claude, noting Wolfers wrote he would "worry even more if we printed $32 trillion," followed by the coffee illustration)*: Printing roughly $32 trillion to pay off the federal debt would cause high inflation, illustrated by a coffee price doubling.
- **Counter-claim ("little effect"):** A par bond-for-money swap leaves private financial wealth ($M + B$) unchanged on day one, so its effect on spending and inflation would be small (or negative if lost bond interest income outweighs any liquidity effect).

### Evaluation criteria

*(Note: Web searches ran before these criteria were written down, so they are evaluation criteria rather than pre-registered predictions.)*

- **Supports a large inflation effect:** Large price-level responses in QE/asset-swap studies; large positive $c_M - c_B$ among actual Treasury holders; weak spending cuts from lost interest income ($c_Y r$); high-inflation episodes driven by asset swaps without fresh unbacked deficits, output collapse, or foreign-currency debt.
- **Supports little effect:** Near-zero price-level responses in large-scale QE (including non-bank deposit creation and zero-interest reserves); small $c_M - c_B$ or offsetting $c_Y r$; clean separation between par asset swaps and fresh deficit monetization.

---

## 2. Three-Part Empirical Evidence

### Part A — Quantitative Easing & Bond-for-Money Swaps (US & Japan)

**QE mechanics:** When a central bank buys bonds from a *commercial bank*, it swaps bonds for **reserves**. When it buys bonds from a *non-bank* (e.g., a pension fund or insurer), it credits the seller's bank with reserves **and** the bank credits the seller's **broad-money bank deposit** (Bank of England, 2014). QE is therefore a partial test of a non-bank bond-for-money swap, though it still differs in scale, reversibility, and reserve remuneration.

| Source | Country & Period | Reserve / Money Regime | Reported Effect | Main Limitation | Verification Level & Checker |
|---|---|---|---|---|---|
| **Bank of England (2014)**, *Money Creation in the Modern Economy* | UK (institutional mechanics) | Reserves + non-bank deposits | Central bank purchases from non-banks create both bank reserves and non-bank bank deposits. | Institutional accounting; does not estimate spending or inflation size. | **Specific figures checked** (Claude) |
| **Fabo, Jančoková, Kempf & Pástor (2021)**, *JME* / NBER w27849 (54-study meta-analysis) | US, UK, Euro area (post-2008) | **Interest-bearing reserves** + non-bank deposits | Per **1% of GDP** of QE: mean peak **~+0.19%** on price level and **~+0.24%** on output. Central-bank authors **report larger QE effects** than independent academics (this shows an affiliation gap, not proof of which group is closer to the true effect). | Far smaller scale than a full debt swap; reversible programs; mixes signaling, duration, and money channels. | **Specific figures checked** (Claude); **Search summary** (Gemini) |
| **Federal Reserve H.4.1 (Dec 16)** | US, current balance sheet | Fed Treasury holdings | Fed already holds **~$4.6T** of Treasuries; if $32T is debt held by the public, **~$27T** remains outside the Fed. | Snapshot; does not estimate behavioral response. | **Primary release** (Claude) |
| **Bank of Japan (Dec 2024)**, *Broad Perspective Review* | Japan, **2001–2006 (QE1)** | **Zero-interest reserves** | Stabilized banking liquidity; **minimal/near-zero inflation** (mild deflation persisted). | Banking balance-sheet repair, entrenched deflationary norm, perceived temporariness. | **Search summary** (Gemini; unchecked against original) |
| **Bank of Japan (Dec 2024)**, *Broad Perspective Review* | Japan, **2013–2024 (QQE/YCC)** | **Mostly interest-bearing / tiered reserves** + non-bank deposits | BoJ absorbed >50% of JGBs; core inflation stayed near 0–2% for ~9 years, rising after 2022 global energy/yen shocks and tight labor markets. | Entrenched deflationary norm; partially remunerated reserves; degraded JGB liquidity. | **Search summary** (Gemini; unchecked against original) |
| **Kandrac & Schlusche (2021)**, *JMCB* / FEDS (FDIC fee IV) | US, post-April 2011 | **Interest-bearing reserves** | Exogenous bank-level reserve increases led to **higher loan growth** and **greater risk-taking**. | Identifies bank-level lending reallocation, not aggregate CPI inflation. | **Abstract only** (Claude); **Search summary & repo audit** (Gemini) |
| **US 2009 & 2020–2022 record** ([019 empirical audit](../investigations/019-money-supply-and-inflation/audits/empirical.md)) | US, 2009 & 2020–2022 | **Interest-bearing reserves** + broad deposits | 2009: base +58.7 log pts, CPI **−0.32%**. 2020–2021: base/M2 surged with ~$5.9T deficits; 2022 CPI **+7.69%**. | Observational; 2009 had deep slack and −20% energy; 2020–2022 mixed fresh fiscal transfers and supply shocks. | **Repo audit** (Gemini; raw FRED series not re-checked here) |

**Extrapolating Fabo et al. (2021) — accounting for the Fed's existing holdings:**
- If Wolfers' $32T refers to debt held by the public, the Fed already holds **~$4.6T** of it (Fed H.4.1), leaving roughly **~$27T** outside the Fed.
- Using a rough, **unverified** US nominal GDP figure (~$32T, placing ~$27T at roughly ~85% of GDP), stretching Fabo et al.'s **0.19% per 1% of GDP** estimate linearly gives a crude price-level increase of **~16%** (vs. ~19% on $32T).
- **Why this extrapolation is unreliable (and should not be used as a forecast):** ~$27T is far outside the QE sizes studied; nonlinearities, capacity limits, and expectation shifts could push the effect *higher*, while reversible/signaling-bundled QE estimates and affiliation differences cut the other way. All it shows is that small effects per 1% of GDP do *not* prove a massive swap would be harmless.

---

### Part B — Spending Out of Liquid Money vs. Assets & Interest Income ($c_M - c_B$ vs. $c_Y r$)

| Source | Country & Period | What It Measures | Reported Effect | Main Limitation | Verification Level & Checker |
|---|---|---|---|---|---|
| **Di Maggio, Kermani & Majlesi (2020)**, *Journal of Finance* | Sweden, administrative microdata | MPC out of unrealized stock capital gains vs. cash dividends | Unrealized capital gains MPC: **~23%** for bottom 50% of wealth vs. **~3%** for top 30%; cash dividends trigger substantially larger spending responses across tiers. | Measures *equities/dividends*, not government bonds vs. cash; Swedish institutions differ from US. | **Specific figures checked** (Claude); **Search summary** (Gemini) |
| **Fagereng, Holm & Natvik (2021)**, *AEJ: Macro* | Norway, administrative lottery panel | 1st-year MPC out of liquid cash windfalls | **~100%** for low-liquidity small prizes (~$1.5k); **just under 50%** for high-liquidity large prizes ($8.3k–$150k), fading over 5 years. | Measures a *net-wealth windfall* (raises $M + B$), **not** a wealth-neutral swap of bonds for money. | **Abstract only** (Claude); **Search summary** (Gemini) |
| **Holm, Paul & Tischbirek (2021)**, *JPE* | Norway, universe of households | Consumption response to monetary-policy shocks across liquidity tiers | Sizable direct cash-flow consumption responses across liquidity tiers; indirect labor-income effects dominate over time. | Norway has widespread variable-rate debt/deposits; the abstract does not mention savers' interest income directly. | **Abstract only** (Claude); **Search summary** (Gemini) |

**Takeaway:** Evidence is **too weak to determine the net sign or size of $(c_M - c_B) - c_Y r$** for a ~$27T swap of US Treasuries into zero-interest money—especially given heavy institutional and foreign official holdings of Treasuries.

---

### Part C — High-Inflation Money-Financing Cases vs. Contrast Cases (and Strongest Findings Against MMT)

| Source / Episode | Country & Period | Key Finding | What Else Was Happening / Main Limitation | Verification Level & Checker |
|---|---|---|---|---|
| **Fischer, Sahay & Végh (2002)**, *JEL* / NBER w8930 | Cross-country panel (high-inflation >100%/yr vs. low-inflation) | Strong short- and long-run link between fiscal deficits, seigniorage, and inflation in **high-inflation** countries, **but no clear relationship (small/insignificant) in low-inflation countries**. Short-run Granger causality often runs from exchange rates and inflation *to* money growth (accommodative policy / inertia), though persistent fiscal deficits are the underlying vulnerability. | High-inflation fiscal-dominance findings do not transfer automatically to low-inflation bond-financed economies like the US. | **Specific figures checked** for low-inflation result (Claude); **Search summary** for causality (Gemini) |
| **Barro & Bianchi (2023 / *EJ* 2026)**, NBER w31838 | 37 OECD countries, 2020–2023 | Pandemic spending scaled by pre-crisis debt and duration strongly predicts cross-country inflation; estimates imply **~80%** of the pandemic spending shock ended up being absorbed via unexpected inflation devaluing debt rather than conventional fiscal offsets. | Estimates how pandemic spending *ended up* being financed under an FTPL framework; does **not** test whether governments *can* raise taxes in time to stop inflation. | **Abstract only** (Claude); **Search summary** (Gemini) |
| **US WWII Yield Curve Control & Postwar Spike** (**BLS MLR 2014**; **Garbade 2020**; **Hall & Sargent 2018**) | US, 1942–1947 (peg ended 1951) | Fed pegged 90-day bills at 0.375% and long bonds at 2.5% without hyperinflation; after wartime OPA price controls ended, 12-month CPI inflation peaked at **20.1% in March 1947** before subsiding. | Wartime price controls suppressed demand until 1946; strong postwar real growth reduced debt-to-GDP. | **Primary article** for 20.1% March 1947 peak (Claude); **Search summary** for Garbade / Hall & Sargent (Gemini) |
| **Sargent (1982)**, *The Ends of Four Big Inflations* | Weimar Germany, Austria, Hungary, Poland (1920s) | Hyperinflations driven by massive **unbacked fiscal deficits** financed by printing money; ended abruptly via credible fiscal-monetary regime change (central-bank lending ban + fiscal balance + nominal anchor). | Fresh deficit monetization (not par bond swaps), war-devastated output, foreign-currency reparations/external debt, collapsing real tax collection. | **Search summary** (Gemini; unchecked against original) |
| **WDI 1960–2024 screen** ([019 empirical audit](../investigations/019-money-supply-and-inflation/audits/empirical.md)) | 214 economies, 1960–2024 | 22/23 complete 5+ yr ≥25% CPI runs (11/11 decade-plus) had positive excess broad-money growth; 56/56 rapid-money runs had positive CPI (31 reached ≥25%). | Observational co-movement; cannot separate money-driven from fiscal, FX, or supply origins. | **Repo audit** (Gemini; raw WDI series not re-checked here) |

### Strongest empirical findings against MMT

1. **Sargent (1982) & Fischer, Sahay & Végh (2002):** Once an economy enters fiscal dominance with persistent unbacked deficits, money-financed deficits reliably produce high inflation, and stopping them historically required binding institutional limits on monetary financing plus fiscal consolidation.
2. **Barro & Bianchi (2023 / 2026):** Across 37 OECD economies in 2020–2023, their estimates indicate roughly 80% of the pandemic spending shock ended up being absorbed through unexpected inflation devaluing debt rather than conventional tax/spending offsets (showing what happened in practice during a major shock, though not testing whether timely tax hikes are feasible).
3. **US 1946–1947 & Kandrac–Schlusche (2021):** Rate pegging under WWII financing was followed by a 20.1% 12-month CPI peak (March 1947) once price controls lifted, and exogenous reserve expansion measurably increases bank lending and risk-taking.

---

## 3. Conclusion & Open Questions

The effect of a permanent ~$27T–$32T bond-for-money swap in the US is **empirically unknown**. Available evidence supports neither the claim that it would be harmless nor the claim that it would double prices—and crude linear extrapolations (16–19%, using an unverified GDP denominator) stretch QE estimates far too far out of sample to serve as a forecast.

**Next empirical questions:**
1. What keeps $r < g$, and does higher debt push $r$ up?
2. Can the central bank hold $r < g$ without feeding inflation?
3. When inflation rises, how fast and reliably can fiscal adjustments act compared with interest-rate changes?
