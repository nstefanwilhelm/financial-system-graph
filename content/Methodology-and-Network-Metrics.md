---
title: "Methodology and Network Metrics"
category: "Playbook"
tags: [methodology, network-analysis, networkx]
---

This page describes how the graph was assembled and reports its structure as measured with the Python library NetworkX. It is rebuilt by running `scripts/analyse_graph.py` after content changes.

## Method

1. **Parsing.** Every Markdown note in `content/` is read and each `[[wikilink]]` is resolved by file name, matching Quartz's shortest-path rule.
2. **Link graph.** Each resolved link from note A to note B is a directed edge A → B. This graph is used for counts, broken links and orphan checks.
3. **Transmission graph.** The landing page, the playbooks and this page are removed, leaving system nodes only. Edges are then oriented by causal direction: a link on a line marked `←` names a driver, so the edge runs from the driver to the note; every other link runs from the note to its target.
4. **Metrics.** In-degree counts the drivers of a node; out-degree counts the nodes it drives. Betweenness centrality is the share of shortest directed paths between all other pairs that pass through a node, normalised to the range 0–1. Articulation points are nodes whose removal disconnects the undirected graph.
5. **Limits.** Edges are unweighted, so a weak channel counts as much as a strong one. Centrality reflects the structure of the graph as written, not measured flows of funds.

## Summary

| Measure | Link graph | Transmission graph |
| ------- | ---------- | ------------------ |
| Nodes | 89 | 82 |
| Directed edges | 590 | 260 |
| Weakly connected components | 1 | 1 |
| Density | 0.075 | 0.039 |
| Largest strongly connected component | — | 72 nodes |
| Cross-layer edges | — | 173 of 260 |
| Broken links | 0 | — |
| Notes without inbound links (excluding index) | 0 | — |

## Top 10 nodes by betweenness centrality

| Rank | Node | Category | In-degree | Out-degree | Betweenness |
| ---- | ---- | -------- | --------- | ---------- | ----------- |
| 1 | [[Inflation]] | FRED Indicator | 3 | 9 | 0.205 |
| 2 | [[Federal Reserve]] | Central Bank | 4 | 8 | 0.181 |
| 3 | [[Government Bond Markets]] | Market Mechanism | 16 | 6 | 0.158 |
| 4 | [[Gross Domestic Product]] | FRED Indicator | 8 | 3 | 0.145 |
| 5 | [[Financial Crises and Contagion Channels]] | Market Mechanism | 7 | 4 | 0.143 |
| 6 | [[Discretionary Spending and Experience Demand]] | Consumer & Media | 6 | 4 | 0.143 |
| 7 | [[Yield Curve]] | Market Mechanism | 5 | 8 | 0.113 |
| 8 | [[Foreign Exchange Markets]] | Market Mechanism | 9 | 4 | 0.097 |
| 9 | [[Bank Lending and Credit Supply]] | Commercial Bank | 11 | 4 | 0.097 |
| 10 | [[Equity Markets]] | Market Mechanism | 9 | 4 | 0.086 |

## Structural roles

- **Transmission hubs (highest out-degree):** [[Inflation]] (9), [[Federal Reserve]] (8), [[Yield Curve]] (8), [[Government Bond Markets]] (6), [[Labour Market Slack]] (6).
- **Convergence points (highest in-degree):** [[Government Bond Markets]] (16), [[Bank Lending and Credit Supply]] (11), [[Repo Market]] (10), [[Equity Markets]] (9), [[Foreign Exchange Markets]] (9).
- **Bridge nodes (highest betweenness):** [[Inflation]], [[Federal Reserve]], [[Government Bond Markets]], [[Gross Domestic Product]], [[Financial Crises and Contagion Channels]].
- **Bottlenecks (highest betweenness per link):** [[Inflation]], [[Federal Reserve]], [[Discretionary Spending and Experience Demand]], [[Gross Domestic Product]], [[Financial Crises and Contagion Channels]].
- **Articulation points:** [[Core and Trimmed-Mean Inflation]], [[Federal Reserve Bank of St. Louis]], [[Financial Conditions Indices]].

### Share of total betweenness by layer

| Layer | Share |
| ----- | ----- |
| Market Mechanism | 49% |
| FRED Indicator | 18% |
| Central Bank | 9% |
| Commercial Bank | 8% |
| Consumer & Media | 7% |
| NBFI | 4% |
| Regulation | 3% |
| Investment Bank | 2% |
| Regional Fed | 1% |

## Propagation from the Federal Reserve

The Federal Reserve reaches 71 of 81 other system nodes along directed paths. Minimum number of steps by layer:

| Layer | Nodes reached | Fewest steps | Median steps |
| ----- | ------------- | ------------ | ------------ |
| Commercial Bank | 5 | 1 | 2 |
| Market Mechanism | 30 | 1 | 2 |
| Regional Fed | 1 | 1 | 1 |
| Regulation | 6 | 1 | 3 |
| Consumer & Media | 6 | 2 | 3 |
| FRED Indicator | 8 | 2 | 3 |
| Investment Bank | 4 | 2 | 5 |
| NBFI | 8 | 2 | 3 |
| Central Bank | 3 | 3 | 3 |

Shortest directed paths to selected nodes:

- [[Federal Reserve]] → [[Quantitative Easing and Tightening]] → [[Bank Reserves]] → [[Commercial Banks]]
- [[Federal Reserve]] → [[Policy Rate Corridor]] → [[Money Market Funds]] → [[Repo Market]] → [[Hedge Funds]]
- [[Federal Reserve]] → [[Monetary Policy Transmission]] → [[Bank Lending and Credit Supply]] → [[Private Credit]]
- [[Federal Reserve]] → [[Foreign Exchange Markets]]
- [[Federal Reserve]] → [[Foreign Exchange Markets]] → [[Inflation]] → [[Real Disposable Income]]
- [[Federal Reserve]] → [[Foreign Exchange Markets]] → [[Inflation]] → [[Real Disposable Income]] → [[Subscription and Streaming Churn]]
- [[Federal Reserve]] → [[Monetary Policy Transmission]] → [[Bank Lending and Credit Supply]] → [[Advertising Spend Cyclicality]]

## Interpretation

Betweenness is concentrated in a small set of nodes. [[Inflation]], [[Federal Reserve]] and [[Government Bond Markets]] lie on the largest shares of shortest directed paths, so a shock is most likely to pass through them on its way between layers. Market mechanisms hold 49% of total betweenness: rates, funding and collateral markets are the connective tissue between institutions.

**Into banking.** The shortest route to commercial banks takes 3 steps: [[Federal Reserve]] → [[Quantitative Easing and Tightening]] → [[Bank Reserves]] → [[Commercial Banks]]. Policy reaches banks first through reserve supply and funding costs; Basel III nodes act on this route as constraints rather than origins, deciding how much of a funding shock becomes a credit-supply shock.

**Into non-banks.** Hedge funds are 4 steps away ([[Federal Reserve]] → [[Policy Rate Corridor]] → [[Money Market Funds]] → [[Repo Market]] → [[Hedge Funds]]) and private credit 3 ([[Federal Reserve]] → [[Monetary Policy Transmission]] → [[Bank Lending and Credit Supply]] → [[Private Credit]]). The decisive mechanism is collateral: repo haircuts, margin and prime brokerage turn price moves into immediate cash demands, and stress returns to sovereign and credit markets through forced sales.

**Into the real economy and the consumer.** Real disposable income is 3 steps away ([[Federal Reserve]] → [[Foreign Exchange Markets]] → [[Inflation]] → [[Real Disposable Income]]); subscription churn 4 and advertising budgets 3. The longer paths pass through inflation, income, labour slack and credit availability. They are consistent with the long and variable lags of monetary policy and with consumer and media indicators reacting later than market-based measures.

