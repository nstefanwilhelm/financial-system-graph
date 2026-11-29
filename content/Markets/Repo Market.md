---
title: "Repo Market"
category: "Market Mechanism"
tags: [money-markets, repo, collateral, liquidity]
fred_series: ["SOFR", "RRPONTSYD", "WRESBAL", "IORB"]
---

A repurchase agreement (repo) is a sale of securities with a commitment to repurchase them at a set price. It is economically a collateralised loan. The US market has three main segments. Tri-party repo settles on a clearing bank's platform, mostly between money funds and dealers. The FICC GCF service is a cleared inter-dealer segment. Bilateral repo is either uncleared or cleared through FICC's sponsored service. Dealers use repo to finance inventories and to lend cash on to hedge funds. An SEC rule phases in central clearing of eligible Treasury repo over 2026–27. Repo is where reserve scarcity, dealer balance-sheet limits and collateral supply meet. In September 2019 overnight repo rates jumped several percentage points within a day.

## Transmission

- → [[SOFR]] — *rate-formation channel*: transaction rates across segments define the benchmark.
- → [[Hedge Funds]] — *funding channel*: repo finances basis and relative-value positions.
- → [[Primary Dealers]] — *funding-cost channel*: repo rates set the carry on dealer inventories.
- → [[Collateral and Margin]] — *haircut channel*: haircuts rise in stress, reducing funding per unit of collateral.
- ← [[Bank Reserves]] — *scarcity channel*: thin reserves lift repo rates.
- ← [[Dealer Balance Sheet Capacity]] — *balance-sheet channel*: reporting-date constraints reduce intermediation.
- ← [[Money Market Funds]] — *cash-supply channel*: fund allocations supply cash.
- ← [[Leverage Ratio and SLR]] — *capital constraint*: repo intermediation consumes exposure.
- ← [[Net Stable Funding Ratio]] — *funding channel*: stable-funding charges on short-term lending raise matched-book costs.

## Public data

[SOFR](https://fred.stlouisfed.org/series/SOFR) · [RRPONTSYD](https://fred.stlouisfed.org/series/RRPONTSYD) · [WRESBAL](https://fred.stlouisfed.org/series/WRESBAL) · [IORB](https://fred.stlouisfed.org/series/IORB)

## Conceptual Terminal Workflow

**Sequence:** `BTMM → GC → WECO`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Is SOFR trading above IORB? | [SOFR](https://fred.stlouisfed.org/series/SOFR), [IORB](https://fred.stlouisfed.org/series/IORB) | BTMM |
| 2 | How much cash remains in ON RRP? | [RRPONTSYD](https://fred.stlouisfed.org/series/RRPONTSYD) | GC |
| 3 | Are reserves nearing the ample threshold? | [WRESBAL](https://fred.stlouisfed.org/series/WRESBAL) | GC |
| 4 | Which settlement or tax dates approach? | — | WECO |

## Sources

- New York Fed, Markets: https://www.newyorkfed.org/markets
- Office of Financial Research, Short-term Funding Monitor: https://www.financialresearch.gov/short-term-funding-monitor/
- SEC: https://www.sec.gov/
