---
title: "Macro-to-Consumer Transmission"
category: "Playbook"
tags: [playbook, consumer, media, transmission, commercial-planning]
fred_series: ["EFFR", "DRCLACBS", "CPIAUCSL", "DSPIC96", "PSAVERT", "UMCSENT", "UNRATE", "PCE", "PCEPI"]
---

A sector-agnostic sequence for translating monetary and credit conditions into consumer demand and commercial profit and loss. It applies to any business selling discretionary goods, experiences, subscriptions or advertising inventory. Work through the stages in order. Each stage asks whether the previous stage's shock is passing through or being absorbed.

## Stage 1 — Policy rates and credit conditions

Inputs: [EFFR](https://fred.stlouisfed.org/series/EFFR), [DRCLACBS](https://fred.stlouisfed.org/series/DRCLACBS).

- [[Federal Reserve]] → [[Effective Federal Funds Rate]] — *interest-rate channel*: the realised policy rate resets the prime rate and card APRs.
- [[Effective Federal Funds Rate]] → [[Household Debt Service]] — *cash-flow channel*: variable-rate consumer debt reprices within weeks.
- [[Bank Lending and Credit Supply]] → [[Consumer Credit Delinquency]] — *credit tightening*: standards tighten as arrears rise, and arrears rise as credit access narrows.

Question: are credit costs rising and access narrowing at the same time?

## Stage 2 — Inflation and real disposable income

Inputs: [CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL), [DSPIC96](https://fred.stlouisfed.org/series/DSPIC96), [PSAVERT](https://fred.stlouisfed.org/series/PSAVERT).

- [[Inflation]] → [[Real Disposable Income]] — *real-income compression*: prices outpacing wages reduce purchasing power.
- [[Real Disposable Income]] → saving rate — a falling saving rate with flat real income means spending is being financed from buffers.

Question: is real income growing, and is spending running ahead of it?

## Stage 3 — Consumer sentiment and labour slack

Inputs: [UMCSENT](https://fred.stlouisfed.org/series/UMCSENT), [UNRATE](https://fred.stlouisfed.org/series/UNRATE).

- [[Labour Market Slack]] → [[Consumer Sentiment]] — *job-security channel*: rising unemployment lifts precautionary saving.
- [[Consumer Sentiment]] → [[Discretionary Spending and Experience Demand]] — *precautionary-saving channel*: deferrable purchases are postponed first.

Question: has job risk started to rise, or is weak sentiment driven by price levels alone?

## Stage 4 — Commercial P&L impact

### 4.1 Discretionary spending and experience demand

Inputs: [PCE](https://fred.stlouisfed.org/series/PCE), [PCEPI](https://fred.stlouisfed.org/series/PCEPI).

- [[Discretionary Spending and Experience Demand]] → [[Earnings and Valuation Multiples]] — *revenue channel*.
- Test pricing power against volume elasticity. If nominal spending holds up while real spending falls, revenue is being sustained by price, and volumes are already contracting.
- Split by income cohort: higher-income demand supported by [[Equity Markets]] wealth can mask weakness elsewhere.

### 4.2 Subscription and streaming churn

- [[Real Disposable Income]] → [[Subscription and Streaming Churn]] — *budget-audit channel*.
- Watch for downtrading to ad-supported tiers: subscriber counts hold, subscription ARPU falls.
- Locate price-elasticity thresholds: increases above the household tolerance level raise voluntary churn non-linearly.
- [[Consumer Credit Delinquency]] → involuntary churn through failed card payments.

### 4.3 Corporate advertising cyclicality

- [[Corporate Bonds and Credit Spreads]] and [[Senior Loan Officer Survey]] → [[Advertising Spend Cyclicality]] — *credit tightening*: dearer finance and margin compression lead firms to cut discretionary marketing.
- Brand budgets are cut before performance budgets.
- A larger ad-supported subscriber base increases exposure to this cycle.

## Conceptual Terminal Workflow

**Sequence:** `ECST → WECO → BI → EQS`

| Step | Analytical Question | Public Proxy (FRED) | Conceptual Terminal Step |
| ---- | ------------------- | ------------------- | ------------------------ |
| 1 | Are policy rates and arrears rising together? | [EFFR](https://fred.stlouisfed.org/series/EFFR), [DRCLACBS](https://fred.stlouisfed.org/series/DRCLACBS) | ECST |
| 2 | Is real income falling as prices rise? | [CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL), [DSPIC96](https://fred.stlouisfed.org/series/DSPIC96) | ECST |
| 3 | Is the saving buffer being drawn down? | [PSAVERT](https://fred.stlouisfed.org/series/PSAVERT) | ECST |
| 4 | Which sentiment and labour releases are due? | [UMCSENT](https://fred.stlouisfed.org/series/UMCSENT), [UNRATE](https://fred.stlouisfed.org/series/UNRATE) | WECO |
| 5 | Which sectors depend most on discretionary volume? | [PCE](https://fred.stlouisfed.org/series/PCE) | BI |
| 6 | Which companies show weakening pricing power? | [PCEPI](https://fred.stlouisfed.org/series/PCEPI) | EQS |

## Output

A one-page note stating, for each stage, whether the shock is passing through or being absorbed, the evidence, and the main risk to the view.
