---
title: "Liquidity Plumbing Monitor"
category: "Playbook"
tags: [playbook, liquidity, repo, reserves]
fred_series: ["WRESBAL", "RRPONTSYD", "WTREGEN", "SOFR", "IORB", "WALCL"]
---

A weekly routine for judging whether dollar liquidity is ample, tightening or scarce. Run it after the Thursday H.4.1 release and around tax dates, quarter-ends and large coupon settlements.

## Steps

1. **Reconcile the balance sheet.** Read [[Federal Reserve Balance Sheet]]: change in total assets ([WALCL](https://fred.stlouisfed.org/series/WALCL)) from [[Quantitative Easing and Tightening]], against changes in the Treasury General Account ([WTREGEN](https://fred.stlouisfed.org/series/WTREGEN)) and ON RRP ([RRPONTSYD](https://fred.stlouisfed.org/series/RRPONTSYD)).
2. **Infer the reserve change.** Confirm against [[Bank Reserves]] ([WRESBAL](https://fred.stlouisfed.org/series/WRESBAL)). Flag when ON RRP is near zero: further drains then fall on reserves.
3. **Check price signals.** Compare [[SOFR]] with IORB ([IORB](https://fred.stlouisfed.org/series/IORB)) within the [[Policy Rate Corridor]]. SOFR persistently above IORB signals reserves near the scarcity threshold.
4. **Check intermediation constraints.** Before reporting dates, note pressure from [[Dealer Balance Sheet Capacity]] and [[Leverage Ratio and SLR]] on the [[Repo Market]].
5. **Check non-bank cash.** Read [[Money Market Funds]] allocation between bills, private repo and the [[Overnight Reverse Repo Facility]].
6. **Write the conclusion.** Classify liquidity as ample, tightening or scarce, with the next scheduled drain.

## Conceptual Terminal Workflow

**Sequence:** `BTMM → GC → WECO`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Is SOFR above IORB? | [SOFR](https://fred.stlouisfed.org/series/SOFR), [IORB](https://fred.stlouisfed.org/series/IORB) | BTMM |
| 2 | How fast are reserves falling? | [WRESBAL](https://fred.stlouisfed.org/series/WRESBAL) | GC |
| 3 | Is the Treasury cash balance rising? | [WTREGEN](https://fred.stlouisfed.org/series/WTREGEN) | GC |
| 4 | Which settlement dates drain cash next? | — | WECO |
