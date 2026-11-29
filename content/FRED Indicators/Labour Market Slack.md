---
title: "Labour Market Slack"
category: "FRED Indicator"
tags: [labour-market, unemployment, wages]
fred_series: ["UNRATE", "U6RATE", "PAYEMS", "JTSJOL", "CES0500000003", "SAHMREALTIME"]
---

Labour market slack is the gap between available and employed labour. The headline unemployment rate (U-3) counts people actively seeking work; U-6 adds marginally attached and involuntary part-time workers. Job openings relative to unemployed people show demand pressure, and average hourly earnings show the resulting wage growth. Unemployment tends to rise slowly at first and then quickly. The Sahm rule flags the start of a recession when the three-month average unemployment rate rises half a percentage point above its low of the previous twelve months.

## Transmission

- → [[Federal Reserve]] — *reaction function*: the employment leg of the mandate.
- → [[Consumer Sentiment]] — *job-security channel*: perceived job risk drives precautionary saving.
- → [[Real Disposable Income]] — *wage channel*: employment and pay determine labour income.
- → [[Consumer Credit Delinquency]] — *income-shock channel*: job loss is the main trigger of arrears.
- → [[Inflation]] — *wage-price channel*.
- → [[Stress Testing and Scenario Design]] — *scenario-severity input*.
- ← [[Gross Domestic Product]] — *output-employment channel*.

## Public data

[UNRATE](https://fred.stlouisfed.org/series/UNRATE) · [U6RATE](https://fred.stlouisfed.org/series/U6RATE) · [PAYEMS](https://fred.stlouisfed.org/series/PAYEMS) · [JTSJOL](https://fred.stlouisfed.org/series/JTSJOL) · [CES0500000003](https://fred.stlouisfed.org/series/CES0500000003) · [SAHMREALTIME](https://fred.stlouisfed.org/series/SAHMREALTIME)

## Conceptual Terminal Workflow

**Sequence:** `ECO → ECST → GC`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Which labour releases fall this week? | — | ECO |
| 2 | Is unemployment rising from its low? | [UNRATE](https://fred.stlouisfed.org/series/UNRATE) | ECST |
| 3 | Are openings falling relative to unemployment? | [JTSJOL](https://fred.stlouisfed.org/series/JTSJOL) | GC |
| 4 | Is wage growth slowing? | [CES0500000003](https://fred.stlouisfed.org/series/CES0500000003) | GC |

## Sources

- BLS, Current Population Survey: https://www.bls.gov/cps/
- BLS, Job Openings and Labor Turnover Survey: https://www.bls.gov/jlt/
