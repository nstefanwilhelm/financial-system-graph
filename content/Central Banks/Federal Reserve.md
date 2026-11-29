---
title: "Federal Reserve"
category: "Central Bank"
tags: [central-bank, monetary-policy, united-states]
fred_series: ["EFFR", "DFEDTARU", "DFEDTARL", "WALCL", "DGS2", "SOFR"]
---

The Federal Reserve System is the central bank of the United States. It comprises the Board of Governors, twelve regional Reserve Banks and the Federal Open Market Committee (FOMC). The FOMC sets a target range for the federal funds rate and keeps overnight rates inside it with administered rates: interest on reserve balances (IORB) and the overnight reverse repo (ON RRP) offering rate. Its statutory objectives are maximum employment and stable prices; the Committee defines price stability as inflation of 2 per cent measured by the PCE price index. The size and composition of the balance sheet form a second instrument, acting mainly through bank reserves and term premia.

## Transmission

- → [[Policy Rate Corridor]] — *interest-rate channel*: FOMC decisions reset IORB and the ON RRP rate, which anchor all overnight dollar rates.
- → [[Federal Reserve Bank of New York]] — *implementation*: the Open Market Desk executes the FOMC directive.
- → [[Quantitative Easing and Tightening]] — *balance-sheet channel*: purchase and run-off decisions change reserve supply and the duration held by private investors.
- → [[Yield Curve]] — *expectations channel*: forward guidance and the Summary of Economic Projections move the expected policy path priced into front-end yields.
- → [[Monetary Policy Transmission]] — *policy impulse*: the rate decision is the starting point of every downstream channel.
- → [[Stress Testing and Scenario Design]] — *supervisory channel*: annual supervisory stress tests set the stress capital buffer for large banks.
- → [[Interest Rate Risk in the Banking Book]] — *backstop channel*: emergency facilities such as the 2023 Bank Term Funding Program lent against securities at par, limiting forced sales.
- ← [[Inflation]] — *reaction function*: realised and expected inflation relative to 2 per cent set the direction of policy.
- ← [[Labour Market Slack]] — *reaction function*: the employment leg of the dual mandate.
- ← [[Financial Crises and Contagion Channels]] — *lender-of-last-resort channel*: systemic stress triggers liquidity facilities and swap-line activation.

## Public data

[EFFR](https://fred.stlouisfed.org/series/EFFR) · [DFEDTARU](https://fred.stlouisfed.org/series/DFEDTARU) · [DFEDTARL](https://fred.stlouisfed.org/series/DFEDTARL) · [WALCL](https://fred.stlouisfed.org/series/WALCL) · [DGS2](https://fred.stlouisfed.org/series/DGS2) · [SOFR](https://fred.stlouisfed.org/series/SOFR)

## Conceptual Terminal Workflow

**Sequence:** `WECO → WIRP → GC → BTMM`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Which policy events fall in the window? | — | WECO |
| 2 | What rate path is priced? | [EFFR](https://fred.stlouisfed.org/series/EFFR) | WIRP |
| 3 | How did two-year yields respond? | [DGS2](https://fred.stlouisfed.org/series/DGS2) | GC |
| 4 | Are overnight rates inside the target range? | [SOFR](https://fred.stlouisfed.org/series/SOFR) | BTMM |

## Sources

- Federal Reserve Board, Monetary policy: https://www.federalreserve.gov/monetarypolicy.htm
- FOMC meeting calendars and statements: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
- H.4.1 Factors affecting reserve balances: https://www.federalreserve.gov/releases/h41/
