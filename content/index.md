---
title: "Global Financial System Graph"
category: "Playbook"
tags: [index, navigation]
---

This graph maps how monetary, credit and liquidity shocks travel through the financial system. Each node is an institution, market mechanism, regulatory constraint or public indicator. Each link states its direction (→ drives, ← driven by) and the channel that carries it. Nodes carry their FRED series so that every mechanism can be checked against public data.

The graph covers central banks and the regional Federal Reserve Banks, commercial and investment banks, non-bank intermediaries, money, bond, credit, derivatives and FX markets, the Basel III framework, and the household and media economy.

## Shock paths

**1. Monetary policy and repo liquidity**
[[Federal Reserve]] → [[Federal Reserve Bank of New York]] → [[Policy Rate Corridor]] → [[Repo Market]] → [[Primary Dealers]] → [[Investment Banks]]

**2. Non-bank contagion and collateral stress**
[[Investment Banks]] → [[Prime Brokerage]] → [[Hedge Funds]] → [[Collateral and Margin]] → [[Non-Bank Financial Intermediation]] → [[Corporate Bonds and Credit Spreads]]

**3. Sovereign and FX rate transmission**
[[Federal Reserve]] and [[European Central Bank]] → [[Yield Curve]] → [[Foreign Exchange Markets]] → [[Dollar Funding and FX Swaps]] → [[Cross-Border Capital Flows]]

**4. Real economy and consumer demand**
[[Effective Federal Funds Rate]] and [[Inflation]] → [[Real Disposable Income]] → [[Discretionary Spending and Experience Demand]], [[Advertising Spend Cyclicality]] and [[Subscription and Streaming Churn]]

## Layers

- Banking and regulation: [[Commercial Banks]] · [[Basel III]] · [[Bank Lending and Credit Supply]]
- Plumbing: [[Money Markets]] · [[Bank Reserves]] · [[Overnight Reverse Repo Facility]] · [[SOFR]]
- Data: [[FRED Data Hub]]

## Desk playbooks

- [[Playbooks/Macro-to-Consumer-Transmission|Macro-to-Consumer Transmission]]
- [[Playbooks/Liquidity-Plumbing-Monitor|Liquidity Plumbing Monitor]]
- [[Playbooks/Policy-Meeting-Review|Policy Meeting Review]]
- [[Playbooks/Data-Release-Assessment|Data Release Assessment]]
- [[Playbooks/Credit-Stress-Monitor|Credit Stress Monitor]]

## Method

[[Methodology-and-Network-Metrics|Methodology and Network Metrics]] sets out how the graph was parsed with NetworkX and which nodes act as transmission hubs and bridges.

---

<small>Terminal function references represent conceptual analytical workflow sequences mapped to public FRED data proxies.</small>
