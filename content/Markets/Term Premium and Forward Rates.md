---
title: "Term Premium and Forward Rates"
category: "Market Mechanism"
tags: [rates, term-premium, forward-rates]
fred_series: ["THREEFYTP10"]
---

Forward rates implied by the yield curve combine the expected path of short rates with a term premium, the extra return investors demand for holding longer-dated bonds instead of rolling short ones. The term premium cannot be observed directly. It is estimated with affine term-structure models, such as the Adrian-Crump-Moench model published by the New York Fed and the Kim-Wright model published by the Federal Reserve Board. Its drivers include inflation uncertainty, the supply of duration (deficits, central bank run-off) and the hedging value of bonds against equity risk.

## Transmission

- → [[Yield Curve]] — *risk-compensation channel*: term premium shifts move long yields independently of policy expectations.
- ← [[Quantitative Easing and Tightening]] — *portfolio-balance channel*: purchases compress and run-off expands the premium.
- ← [[Fiscal Policy and Sovereign Debt]] — *supply channel*: larger issuance raises the duration investors must absorb.

## Public data

[THREEFYTP10](https://fred.stlouisfed.org/series/THREEFYTP10)

## Sources

- New York Fed, Treasury term premia: https://www.newyorkfed.org/research/data_indicators/term-premia-tabs
- Federal Reserve, Monetary policy: https://www.federalreserve.gov/monetarypolicy.htm
