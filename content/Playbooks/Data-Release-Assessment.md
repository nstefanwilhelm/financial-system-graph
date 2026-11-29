---
title: "Data Release Assessment"
category: "Playbook"
tags: [playbook, macro-data, inflation, gdp, labour]
fred_series: ["CPIAUCSL", "CPILFESL", "MEDCPIM158SFRBCLE", "GDPC1", "UNRATE", "PAYEMS"]
---

A routine for assessing a major macro release (inflation, GDP or labour data) within the first hour and placing it in the policy context.

## Steps

1. **Set the calendar.** List the week's releases and expected outcomes for [[Inflation]], [[Gross Domestic Product]] and [[Labour Market Slack]] ([UNRATE](https://fred.stlouisfed.org/series/UNRATE)).
2. **Read the headline and core.** For inflation, compare headline ([CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL)) with core ([CPILFESL](https://fred.stlouisfed.org/series/CPILFESL)) and with [[Core and Trimmed-Mean Inflation]] ([MEDCPIM158SFRBCLE](https://fred.stlouisfed.org/series/MEDCPIM158SFRBCLE)). Identify which components drove the surprise.
3. **Account for revisions.** For GDP ([GDPC1](https://fred.stlouisfed.org/series/GDPC1)) and payrolls ([PAYEMS](https://fred.stlouisfed.org/series/PAYEMS)), check revisions to prior periods and compare vintages in the [[FRED Data Hub]] (ALFRED).
4. **Check units and adjustment.** Confirm seasonal adjustment, annualisation and units before comparing with consensus.
5. **Map to policy.** State how the release moves the reaction function of the [[Federal Reserve]]. Check the repricing on the [[Yield Curve]].
6. **Write the conclusion.** Three bullet points: surprise, driver, policy implication.

## Conceptual Terminal Workflow

**Sequence:** `ECO → ECST → GC → WIRP`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Which releases fall this week? | — | ECO |
| 2 | Did core surprise more than headline? | [CPILFESL](https://fred.stlouisfed.org/series/CPILFESL) | ECST |
| 3 | Were prior periods revised materially? | [PAYEMS](https://fred.stlouisfed.org/series/PAYEMS) | GC |
| 4 | Did policy expectations reprice? | — | WIRP |
