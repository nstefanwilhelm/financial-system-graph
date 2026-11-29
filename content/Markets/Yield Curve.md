---
title: "Yield Curve"
category: "Market Mechanism"
tags: [rates, term-structure, treasuries]
fred_series: ["DGS3MO", "DGS2", "DGS10", "DGS30", "T10Y2Y", "THREEFYTP10", "MORTGAGE30US"]
---

The yield curve plots government bond yields against maturity. Each yield combines the expected path of short-term policy rates with a term premium that compensates for holding duration risk. Analysts summarise the curve by level, slope (for example ten-year minus two-year) and curvature. The front end tracks policy expectations closely. The long end also reflects inflation uncertainty, the supply of government debt and global demand for safe assets. Because sovereign yields are the base rate for mortgages, corporate bonds and equity discount rates, curve moves spread across asset classes.

## Transmission

- → [[Net Interest Margin]] — *term-spread channel*: the slope sets the return on maturity transformation.
- → [[Equity Markets]] — *discount-rate channel*: higher long yields reduce the present value of future earnings.
- → [[Foreign Exchange Markets]] — *rate-differential channel*: front-end spreads between economies drive currency pairs.
- → [[Corporate Bonds and Credit Spreads]] — *base-rate channel*: all-in corporate yields build on the sovereign curve.
- → [[Household Debt Service]] — *mortgage channel*: long-dated yields set fixed mortgage rates.
- → [[Interest Rate Risk in the Banking Book]] — *valuation channel*: higher yields reduce the value of fixed-rate assets.
- → [[Pension Funds and Insurers]] — *valuation channel*: long yields set the discount rate on liabilities.
- → [[Yield Curve Inversion]] — *slope signal*: a negative slope marks a recognised late-cycle state.
- ← [[Federal Reserve]] — *expectations channel*: guidance moves front-end yields.
- ← [[Term Premium and Forward Rates]] — *risk-compensation channel*: term premium shifts move long yields without policy news.
- ← [[Inflation]] — *inflation-compensation channel*: higher expected inflation lifts nominal yields.
- ← [[Monetary Policy Transmission]] — *policy impulse*.

## Public data

[DGS3MO](https://fred.stlouisfed.org/series/DGS3MO) · [DGS2](https://fred.stlouisfed.org/series/DGS2) · [DGS10](https://fred.stlouisfed.org/series/DGS10) · [DGS30](https://fred.stlouisfed.org/series/DGS30) · [T10Y2Y](https://fred.stlouisfed.org/series/T10Y2Y) · [THREEFYTP10](https://fred.stlouisfed.org/series/THREEFYTP10) · [MORTGAGE30US](https://fred.stlouisfed.org/series/MORTGAGE30US)

## Conceptual Terminal Workflow

**Sequence:** `GC → CRVF → WB → WIRP`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Is the two-to-ten-year slope negative? | [T10Y2Y](https://fred.stlouisfed.org/series/T10Y2Y) | GC |
| 2 | Which maturity segment moved most? | [DGS2](https://fred.stlouisfed.org/series/DGS2), [DGS10](https://fred.stlouisfed.org/series/DGS10) | CRVF |
| 3 | Is the move global or domestic? | — | WB |
| 4 | Policy expectations or term premium? | [THREEFYTP10](https://fred.stlouisfed.org/series/THREEFYTP10) | WIRP |

## Sources

- US Treasury, Daily Treasury par yield curve rates: https://home.treasury.gov/resource-center/data-chart-center/interest-rates
- Federal Reserve, Monetary policy: https://www.federalreserve.gov/monetarypolicy.htm
