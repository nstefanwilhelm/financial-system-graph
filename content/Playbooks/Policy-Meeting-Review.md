---
title: "Policy Meeting Review"
category: "Playbook"
tags: [playbook, central-banks, rates, communication]
fred_series: ["EFFR", "DGS2", "DGS10", "T10YIE", "DTWEXBGS"]
---

A routine for previewing and reviewing a central bank policy meeting. It separates what was expected from what was new, and traces the reaction across rates, FX and risk assets.

## Steps

1. **Establish the baseline.** Record the policy decision priced before the meeting and the scheduled communication (statement, projections, press conference, minutes) for the [[Federal Reserve]], [[European Central Bank]] or [[Bank of England]].
2. **Identify the surprise.** Compare the decision and guidance with the baseline. Separate rate surprises from guidance and balance-sheet surprises ([[Quantitative Easing and Tightening]]).
3. **Trace the curve.** Measure the change in two-year ([DGS2](https://fred.stlouisfed.org/series/DGS2)) and ten-year ([DGS10](https://fred.stlouisfed.org/series/DGS10)) yields on the [[Yield Curve]]. Front-end moves indicate a change in expected policy; long-end moves without front-end moves point to [[Term Premium and Forward Rates]].
4. **Check inflation compensation.** Read ten-year breakevens ([T10YIE](https://fred.stlouisfed.org/series/T10YIE)) on [[Real Rates and Breakevens]] for evidence on credibility.
5. **Check cross-asset transmission.** Read [[Foreign Exchange Markets]] (broad dollar, [DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS)) and [[Equity Markets]].
6. **Write the conclusion.** Three lines: what changed, which channel carried it, and what data would reverse it.

## Conceptual Terminal Workflow

**Sequence:** `WECO → WIRP → GC → BTMM`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | When are statement and press conference? | — | WECO |
| 2 | What was priced beforehand? | [EFFR](https://fred.stlouisfed.org/series/EFFR) | WIRP |
| 3 | Did two- and ten-year yields diverge? | [DGS2](https://fred.stlouisfed.org/series/DGS2), [DGS10](https://fred.stlouisfed.org/series/DGS10) | GC |
| 4 | Did money-market rates move with policy? | [EFFR](https://fred.stlouisfed.org/series/EFFR) | BTMM |
