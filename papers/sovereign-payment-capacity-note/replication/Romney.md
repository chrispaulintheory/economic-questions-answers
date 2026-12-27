# Did Treasury lose its buyers?

**The United States issues dollars. Greece cannot issue euros on its own authority.** In the [May 17, 2012 recording](https://www.motherjones.com/politics/2012/09/full-transcript-mitt-romney-secret-video/), Romney reported John Whitehead’s warning of a failed auction and rising rates once Fed purchases stopped. Romney then said China and Russia had stopped lending.

## 1. Auctions cleared after QE3

**Zero shortfalls in 1,608 published results, including all 584 after October 29, 2014.** A shortfall means competitive plus noncompetitive awards inside the public offering fell below the announced amount. Fed rollovers are outside it. The [FOMC](https://www.federalreserve.gov/newsevents/pressreleases/monetary20141029a.htm) ended net purchases and kept rollovers. This tests the end of net buying. A complete Fed exit did not occur.

| Nominal ten-year auction | Stop yield | Bid to cover | Dealer bids / offer | SOMA add-on ($bn) |
|---|---:|---:|---:|---:|
| July 13, 2011 | 2.918% | 3.17 | 2.098× | 0 |
| Aug 10, after the [downgrade](https://www.gao.gov/assets/gao-15-476.pdf#page=34) | 2.140% | 3.22 | 1.934× | 0.735 |
| Oct 8, 2014 | 2.381% | 2.52 | 1.870× | 0 |
| Nov 12, after QE3 | 2.365% | 2.52 | 1.763× | 0.032 |

Dealer bids exceeded the offering every time. Across 72 nominal ten-year sales including reopenings and 1,068 bills including 51 cash management bills, minimum dealer coverage was 1.503× and 2.250× respectively. Dealers averaged 67.47% and 84.74% of competitive tenders but won 36.38% and 62.68% of public awards. These are auction averages. Gross bids span prices.

Ten-year stop yields averaged 2.385% before the decision and 2.014% afterward. Of 26 subsequent sales, 11 had a Fed rollover. None of the 375 subsequent bills did. Bill discount rates rose on average from 0.076% to 0.225%. The ten-year stop reached 2.485% in December 2016. **No immediate surge or auction failure followed.** This comparison does not isolate a causal rate effect.

Daily ten-year **par** yields were 3.04% on December 31, 2013, already 2.34% on the decision date, 1.37% on July 5, 2016 and 2.45% on December 30. The decline began before QE3 ended.

## 2. Foreign holdings fell without disrupting placement

[Treasury TIC](https://ticdata.treasury.gov/Publish/mfhhis01.csv) reports month-end holdings in billions of dollars. From March through May 2012 mainland China went 1,144.0 → 1,164.4 → 1,164.0 and Russia 151.1 → 155.4 → 156.3. Neither series shows a sustained retreat then.

During calendar 2016 holdings fell **$187.7bn for China and $6.0bn for Russia**. All 266 auctions filled. The larger Chinese decline of $221.9bn runs from June 2015 to November 2016. Russia rose $14.6bn over that interval. All 383 auctions from July 2015 through November 2016 filled.

A private resale transfers the bond to the buyer and the payment to the seller. Between deposit customers of different banks, reserves move between banks and Treasury’s balance stays unchanged. Redemption is a separate Treasury payment. Valuation, maturities and custody location affect reported holdings, which cannot identify net sales or auction bids.

## What survived review of bc40cfc

The [New York Fed policy](https://www.newyorkfed.org/markets/pridealers_policies_100111.html) (§I, Business standards) expected pro rata bids at reasonable prices. The [October 31 list](https://www.newyorkfed.org/newsevents/news/markets/2011/an111031a.html) names 21 dealers. Aggregate bids cannot prove individual compliance. The two NYFed PDFs are print copies of those pages. The proposed agency PDF address returned an error.

Lean verifies a possible path under assumed dealer demand and liquidity. With no fresh reserves or usable advance, active buyers can settle one indivisible bill exactly when p ≤ b + r0. Without buyers the limit is b. The original zero-reserve proofs still pass. The $50bn stress cap misses 32 dates. The 28 count applies to half removal. [OMT](https://www.ecb.europa.eu/press/pr/date/2012/html/pr120906_1.en.html) concerned secondary markets, separate from a hypothetical direct advance.

## Replay

Run `python3 -B romney.py` offline or `python3 -B romney.py --refresh ../new-data` with curl in a fresh destination. The script matches [TreasuryDirect](https://www.treasurydirect.gov/auctions/auction-query/) against [FiscalData](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/) by auction date and CUSIP, checking total awards, dealer tenders and SOMA. It retains TreasuryDirect fields for 2011–16 and reads 84 TIC months per country for 2011–17. June 2011 uses series XII. See TIC notes 16–17 for breaks in June and December. Daily par rates come from the archived Treasury series.
