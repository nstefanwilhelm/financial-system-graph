---
title: "Basel III"
category: "Regulation"
tags: [basel-iii, bank-capital, liquidity-regulation, bcbs]
fred_series: ["WRESBAL", "DRTSCILM", "USNIM"]
---

Basel III is the international framework for bank capital and liquidity agreed by the Basel Committee on Banking Supervision after the 2007–09 crisis. The core standards, published in 2010 and revised in 2011, raised the quantity and quality of capital (common equity Tier 1), added a non-risk-based leverage ratio, two liquidity standards and a system of buffers: capital conservation, countercyclical and, for global systemically important banks, a surcharge. A second package finalised in December 2017 revised the calculation of risk-weighted assets and introduced an output floor of 72.5 per cent on internal-model results. Implementation timelines and calibration differ by jurisdiction.

## Components

[[CET1 Capital Requirements]] · [[Liquidity Coverage Ratio]] · [[Net Stable Funding Ratio]] · [[Leverage Ratio and SLR]] · [[Countercyclical Capital Buffer]] · [[G-SIB Surcharge]] · [[Stress Testing and Scenario Design]]

## Transmission

- → [[Commercial Banks]] — *capital and liquidity constraint*: binding ratios limit balance-sheet growth and shape asset mix.
- → [[Dealer Balance Sheet Capacity]] — *balance-sheet channel*: leverage-ratio and surcharge rules raise the cost of low-margin intermediation.
- → [[Bank Lending and Credit Supply]] — *capital channel*: banks near buffer thresholds restrict lending and distributions.
- → [[Government Bond Markets]] — *liquidity-regulation channel*: liquidity standards create structural demand for sovereign securities.
- ← [[Bank for International Settlements]] — *standard-setting channel*: the BCBS agrees the minimum standards.
- ← [[Financial Crises and Contagion Channels]] — *regulatory response*: the 2007–09 crisis exposed thin capital and liquidity.

## Public data

[WRESBAL](https://fred.stlouisfed.org/series/WRESBAL) · [DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM) · [USNIM](https://fred.stlouisfed.org/series/USNIM)

## Conceptual Terminal Workflow

**Sequence:** `FA → EQS → GC → WECO`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | How much CET1 headroom sits above requirements? | — | FA |
| 2 | Which peers operate closest to buffers? | — | EQS |
| 3 | Is liquidity tightening as reserves fall? | [WRESBAL](https://fred.stlouisfed.org/series/WRESBAL) | GC |
| 4 | Are lending standards tightening in response? | [DRTSCILM](https://fred.stlouisfed.org/series/DRTSCILM) | WECO |

## Sources

- BIS, Basel III: international regulatory framework for banks: https://www.bis.org/bcbs/basel3.htm
- BIS, The Basel Framework: https://www.bis.org/basel_framework/
- BCBS, Basel III: Finalising post-crisis reforms (2017): https://www.bis.org/bcbs/publ/d424.htm
