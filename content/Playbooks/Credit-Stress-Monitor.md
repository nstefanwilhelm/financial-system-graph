---
title: "Credit Stress Monitor"
category: "Playbook"
tags: [playbook, credit, spreads, private-credit, banks]
fred_series: ["BAMLH0A0HYM2", "BAMLC0A0CM", "DRTSCILM", "DRCLACBS", "NFCI"]
---

A monthly routine for detecting credit deterioration early across public markets, banks, non-banks and households.

## Steps

1. **Public spreads.** Read high-yield ([BAMLH0A0HYM2](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)) and investment-grade ([BAMLC0A0CM](https://fred.stlouisfed.org/series/BAMLC0A0CM)) spreads on [[Corporate Bonds and Credit Spreads]]. Note whether widening is broad or concentrated in lower ratings.
2. **Bank credit supply.** Read [[Senior Loan Officer Survey]] ([DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM)) and capital headroom under [[Basel III]].
3. **Non-bank credit.** Review [[Private Credit]] (interest coverage, payment-in-kind use), [[Leveraged Loans]] and [[CLOs and Structured Credit]] (downgrades into CCC, coverage-test cushions).
4. **Household credit.** Read [[Consumer Credit Delinquency]] ([DRCLACBS](https://fred.stlouisfed.org/series/DRCLACBS)).
5. **Aggregate conditions.** Check [[Financial Conditions Indices]] ([NFCI](https://fred.stlouisfed.org/series/NFCI)).
6. **Contagion check.** Identify which [[Financial Crises and Contagion Channels]] are active: funding, fire-sale or counterparty.
7. **Write the conclusion.** Rate each segment stable, deteriorating or stressed, with the indicator that would change the rating.

## Conceptual Terminal Workflow

**Sequence:** `GC → ALLQ → FA → WECO`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Is spread widening broad or concentrated? | [BAMLH0A0HYM2](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | GC |
| 2 | Is secondary liquidity thinning? | — | ALLQ |
| 3 | Which issuers have weakening interest cover? | — | FA |
| 4 | When is the next lending survey? | [DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM) | WECO |
