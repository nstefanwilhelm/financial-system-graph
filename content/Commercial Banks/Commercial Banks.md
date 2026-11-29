---
title: "Commercial Banks"
category: "Commercial Bank"
tags: [commercial-banks, credit, deposits, maturity-transformation]
fred_series: ["TOTLL", "DPSACBW027SBOG", "USNIM", "DRTSCILM"]
---

Commercial banks take deposits, extend loans, run payment accounts and hold reserves at the central bank. They transform short-term, largely demandable liabilities into longer-term loans and securities, which makes them the principal route by which policy rates reach households and smaller firms. Their capacity to lend is bounded by funding costs, capital headroom under [[Basel III]], liquidity requirements and risk appetite. Deposit insurance and access to the central bank's lending facilities support confidence in the funding base; both come with prudential supervision.

## Transmission

- → [[Bank Lending and Credit Supply]] — *bank-lending channel*: funding costs and capital headroom determine the volume and price of new credit.
- → [[Payment Systems]] — *settlement channel*: banks are the direct participants in real-time gross settlement systems.
- → [[Government Bond Markets]] — *balance-sheet channel*: banks hold sovereign securities as high-quality liquid assets and investment portfolios.
- ← [[Bank Reserves]] — *liquidity channel*: reserve balances are banks' most liquid asset and the medium of interbank settlement.
- ← [[Basel III]] — *capital and liquidity constraint*: minimum ratios and buffers limit balance-sheet growth.
- ← [[Deposit Funding]] — *funding channel*: the cost and stability of deposits set the base cost of lending.
- ← [[European Central Bank]] — *funding and supervisory channel*: refinancing terms and direct supervision for euro area banks.

## Public data

[TOTLL](https://fred.stlouisfed.org/series/TOTLL) · [DPSACBW027SBOG](https://fred.stlouisfed.org/series/DPSACBW027SBOG) · [USNIM](https://fred.stlouisfed.org/series/USNIM) · [DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM)

## Conceptual Terminal Workflow

**Sequence:** `GC → EQS → FA → WECO`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Is aggregate loan growth slowing? | [TOTLL](https://fred.stlouisfed.org/series/TOTLL) | GC |
| 2 | Which banks run thinnest capital headroom? | — | EQS |
| 3 | Are margins compressing as deposits reprice? | [USNIM](https://fred.stlouisfed.org/series/USNIM) | FA |
| 4 | When is the next lending survey? | [DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM) | WECO |

## Sources

- Federal Reserve, H.8 Assets and liabilities of commercial banks: https://www.federalreserve.gov/releases/h8/
- FDIC: https://www.fdic.gov/
- BIS, Basel III: https://www.bis.org/bcbs/basel3.htm
