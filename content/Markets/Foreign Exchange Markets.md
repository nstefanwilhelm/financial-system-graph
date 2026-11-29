---
title: "Foreign Exchange Markets"
category: "Market Mechanism"
tags: [fx, exchange-rates, dollar, carry-trade]
fred_series: ["DTWEXBGS", "DEXUSEU", "DEXJPUS", "DGS2"]
---

The foreign-exchange market is the largest financial market by turnover. Most activity is in FX swaps and forwards rather than spot, and the US dollar is on one side of most trades. Exchange rates respond to interest-rate differentials, relative growth, terms of trade, risk sentiment and current-account positions. A broad dollar appreciation tightens financial conditions outside the United States, because a large share of cross-border debt and trade invoicing is in dollars. Exchange-rate moves feed into domestic inflation through import prices.

## Transmission

- → [[Cross-Border Capital Flows]] — *exchange-rate channel*: currency moves change the return on foreign assets and the burden of dollar debt.
- → [[Inflation]] — *import-price channel*: depreciation raises import prices; appreciation lowers them.
- → [[Dollar Funding and FX Swaps]] — *hedging channel*: hedging demand sets the cross-currency basis.
- → [[Sovereign Wealth Funds]] — *reserve channel*: intervention and terms-of-trade gains build reserves.
- ← [[Yield Curve]] — *rate-differential channel*.
- ← [[Real Rates and Breakevens]] — *real-rate-differential channel*.
- ← [[Federal Reserve]] — *exchange-rate channel*: the Fed's path anchors the dollar side of most pairs.
- ← [[European Central Bank]] — *exchange-rate channel*.
- ← [[Bank of England]] — *exchange-rate channel*.
- ← [[Bank of Japan]] — *carry channel*: low yen rates make the yen a funding currency.
- ← [[Euro Short-Term Rate]] — *rate-differential channel*.
- ← [[Payment Systems]] — *settlement-risk channel*.
- ← [[Monetary Policy Transmission]] — *policy impulse*.

## Public data

[DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS) · [DEXUSEU](https://fred.stlouisfed.org/series/DEXUSEU) · [DEXJPUS](https://fred.stlouisfed.org/series/DEXJPUS) · [DGS2](https://fred.stlouisfed.org/series/DGS2)

## Conceptual Terminal Workflow

**Sequence:** `WIRP → GC → ECST`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | How far do policy paths diverge? | — | WIRP |
| 2 | Do two-year spreads explain the move? | [DGS2](https://fred.stlouisfed.org/series/DGS2) | GC |
| 3 | Is the broad dollar strengthening? | [DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS) | GC |
| 4 | Which economies import the inflation? | — | ECST |

## Sources

- BIS statistics: https://www.bis.org/statistics/
- Federal Reserve, Monetary policy: https://www.federalreserve.gov/monetarypolicy.htm
- IMF: https://www.imf.org/
