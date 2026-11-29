---
title: "Benchmark Transition (LIBOR to SOFR)"
category: "Market Mechanism"
tags: [reference-rates, libor, sofr, fallbacks]
fred_series: ["SOFR"]
---

LIBOR was based on panel banks' estimates of unsecured borrowing costs. As interbank term lending dwindled, those estimates rested on few transactions and proved open to manipulation. Authorities therefore moved markets to overnight risk-free rates: SOFR in dollars, SONIA in sterling, €STR in euros. Panel-based US dollar LIBOR ceased after 30 June 2023. Legacy derivatives moved through ISDA fallbacks to compounded SOFR plus a fixed spread adjustment equal to the historical median LIBOR-SOFR difference. Loans and bonds were amended or covered by statutory replacement. Because SOFR carries no bank credit premium, bank funding stress no longer passes automatically into floating-rate borrowers' coupons.

## Transmission

- → [[SOFR]] — *benchmark channel*: contracts migrated to SOFR references.
- → [[Derivatives Markets]] — *fallback channel*: legacy swaps converted under ISDA protocols.
- → [[Leveraged Loans]] — *documentation channel*: loans repriced to SOFR plus credit spread adjustments.
- ← [[Financial Crises and Contagion Channels]] — *regulatory response*: the 2007–09 crisis and later rate-manipulation cases exposed the benchmark's weaknesses.

## Public data

[SOFR](https://fred.stlouisfed.org/series/SOFR)

## Sources

- Alternative Reference Rates Committee: https://www.newyorkfed.org/arrc
- ISDA: https://www.isda.org/
