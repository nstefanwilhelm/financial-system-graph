---
title: "Inflation"
category: "FRED Indicator"
tags: [inflation, cpi, pce, price-stability]
fred_series: ["CPIAUCSL", "CPILFESL", "PCEPI", "PCEPILFE", "EFFR"]
---

Inflation is the rate at which the general price level rises. In the United States two measures dominate. The consumer price index (CPI), published by the Bureau of Labor Statistics, is used for indexation and attracts most market attention. The PCE price index, published by the Bureau of Economic Analysis, has broader coverage and weights that update with spending patterns; the FOMC states its 2 per cent objective in PCE terms. CPI gives housing a larger weight, measured through owners' equivalent rent, which lags market rents. Quality adjustments affect measured prices for goods such as electronics. Core measures exclude food and energy.

## Transmission

- → [[Federal Reserve]] — *reaction function*: inflation relative to target drives the policy path.
- → [[European Central Bank]] — *reaction function*: euro area HICP plays the same role.
- → [[Bank of England]] — *reaction function*: UK CPI against the remit target.
- → [[Bank of Japan]] — *reaction function*: sustained inflation conditions normalisation.
- → [[Real Disposable Income]] — *real-income compression*: prices rising faster than wages erode purchasing power.
- → [[Real Rates and Breakevens]] — *expectations channel*: realised inflation shifts expected inflation.
- → [[Yield Curve]] — *inflation-compensation channel*.
- → [[Consumer Sentiment]] — *perceived-price channel*: high price levels depress sentiment even as inflation slows.
- → [[Core and Trimmed-Mean Inflation]] — *decomposition*: underlying measures filter component noise.
- ← [[Foreign Exchange Markets]] — *import-price channel*.
- ← [[Labour Market Slack]] — *wage channel*: tight labour markets sustain services inflation.
- ← [[Discretionary Spending and Experience Demand]] — *demand channel*: strong services demand supports services prices.

## Public data

[CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL) · [CPILFESL](https://fred.stlouisfed.org/series/CPILFESL) · [PCEPI](https://fred.stlouisfed.org/series/PCEPI) · [PCEPILFE](https://fred.stlouisfed.org/series/PCEPILFE) · [EFFR](https://fred.stlouisfed.org/series/EFFR)

## Conceptual Terminal Workflow

**Sequence:** `ECO → ECST → GC → WIRP`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | When is the next CPI release? | — | ECO |
| 2 | Is core inflation running above trend? | [CPILFESL](https://fred.stlouisfed.org/series/CPILFESL) | ECST |
| 3 | Is PCE diverging from CPI? | [PCEPI](https://fred.stlouisfed.org/series/PCEPI) | GC |
| 4 | How did rate expectations reprice? | [EFFR](https://fred.stlouisfed.org/series/EFFR) | WIRP |

## Sources

- BLS, Consumer Price Index: https://www.bls.gov/cpi/
- BEA, PCE price index: https://www.bea.gov/data/personal-consumption-expenditures-price-index
- Federal Reserve, Monetary policy: https://www.federalreserve.gov/monetarypolicy.htm
