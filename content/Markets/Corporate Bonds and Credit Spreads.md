---
title: "Corporate Bonds and Credit Spreads"
category: "Market Mechanism"
tags: [credit, corporate-bonds, spreads, risk-appetite]
fred_series: ["BAMLC0A0CM", "BAMLH0A0HYM2", "DRTSCILM"]
---

Corporate bonds are debt securities issued by companies. Their yield exceeds the government yield of similar maturity by a credit spread, which compensates for expected default losses, uncertainty about those losses and lower liquidity. Option-adjusted spreads on investment-grade and high-yield indices are the standard summary of corporate credit conditions. Spreads widen when growth expectations fall, when funds face outflows, or when dealer capacity to absorb sales is limited. Wider spreads raise the cost of refinancing upcoming maturities.

## Transmission

- → [[Advertising Spend Cyclicality]] — *credit tightening*: dearer financing pushes firms to protect cash by cutting discretionary costs.
- → [[Equity Markets]] — *risk-premium channel*: credit and equity risk premia move together.
- → [[Gross Domestic Product]] — *investment channel*: higher borrowing costs defer capital expenditure.
- → [[Financial Conditions Indices]] — *index input*: spreads are a core component of conditions indices.
- → [[Stress Testing and Scenario Design]] — *scenario input*: spread shocks anchor severity.
- ← [[Yield Curve]] — *base-rate channel*.
- ← [[Credit Ratings]] — *rating-migration channel*: downgrades, especially to sub-investment grade, force selling.
- ← [[Non-Bank Financial Intermediation]] — *fire-sale channel*.
- ← [[Investment Banks]] — *underwriting channel*.
- ← [[CLOs and Structured Credit]] — *risk-appetite channel*.

## Public data

[BAMLC0A0CM](https://fred.stlouisfed.org/series/BAMLC0A0CM) · [BAMLH0A0HYM2](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) · [DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM)

## Conceptual Terminal Workflow

**Sequence:** `GC → ALLQ → WECO`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Are high-yield spreads widening faster than investment grade? | [BAMLH0A0HYM2](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | GC |
| 2 | Is the move rates or credit? | [BAMLC0A0CM](https://fred.stlouisfed.org/series/BAMLC0A0CM) | GC |
| 3 | Where are dealers quoting size? | — | ALLQ |
| 4 | Are bank standards tightening alongside? | [DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM) | WECO |

## Sources

- Federal Reserve, Financial Stability Report: https://www.federalreserve.gov/publications/financial-stability-report.htm
- FINRA, Fixed income data (TRACE): https://www.finra.org/finra-data/fixed-income
