---
title: "Gross Domestic Product"
category: "FRED Indicator"
tags: [gdp, output, national-accounts, revisions]
fred_series: ["GDPC1", "GDP", "A191RL1Q225SBEA"]
---

Gross domestic product measures the value of final goods and services produced in an economy. The expenditure approach sums consumption, investment, government purchases and net exports; the income approach (gross domestic income) sums wages, profits and taxes; the two differ by a statistical discrepancy. Real GDP removes price effects using chained indices. The BEA publishes an advance estimate about a month after the quarter ends, followed by revisions as fuller source data arrive. Revisions can change the reading of a quarter, so vintage data from ALFRED are needed to evaluate what was known at the time.

## Transmission

- → [[Labour Market Slack]] — *output-employment channel*: output below potential raises unemployment.
- → [[Earnings and Valuation Multiples]] — *revenue channel*: nominal growth drives corporate revenue.
- → [[Fiscal Policy and Sovereign Debt]] — *automatic-stabiliser channel*: weaker growth lowers receipts and raises transfers.
- ← [[Discretionary Spending and Experience Demand]] — *consumption channel*: personal consumption is roughly two-thirds of US GDP.
- ← [[Bank Lending and Credit Supply]] — *credit channel*: credit availability drives investment.
- ← [[Fiscal Policy and Sovereign Debt]] — *demand channel*.
- ← [[Corporate Bonds and Credit Spreads]] — *investment channel*.
- ← [[Financial Conditions Indices]] — *leading signal*: tighter conditions precede slower growth.
- ← [[Yield Curve Inversion]] — *expectations signal*.
- ← [[Federal Reserve Bank of Chicago]] — *information channel*: activity index provides an early read.

## Public data

[GDPC1](https://fred.stlouisfed.org/series/GDPC1) · [GDP](https://fred.stlouisfed.org/series/GDP) · [A191RL1Q225SBEA](https://fred.stlouisfed.org/series/A191RL1Q225SBEA)

## Conceptual Terminal Workflow

**Sequence:** `ECO → ECST → GC`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | When is the advance estimate due? | — | ECO |
| 2 | Which components drove the quarter? | [GDPC1](https://fred.stlouisfed.org/series/GDPC1) | ECST |
| 3 | How large were past revisions? | [GDPC1](https://alfred.stlouisfed.org/series?seid=GDPC1) | GC |
| 4 | Is annualised growth above trend? | [A191RL1Q225SBEA](https://fred.stlouisfed.org/series/A191RL1Q225SBEA) | GC |

## Sources

- BEA, Gross domestic product: https://www.bea.gov/data/gdp/gross-domestic-product
- ALFRED: https://alfred.stlouisfed.org/
- IMF, World Economic Outlook: https://www.imf.org/en/Publications/WEO
