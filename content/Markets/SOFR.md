---
title: "SOFR"
category: "Market Mechanism"
tags: [reference-rates, repo, benchmarks]
fred_series: ["SOFR", "SOFR30DAYAVG"]
---

The Secured Overnight Financing Rate (SOFR) measures the cost of borrowing cash overnight against Treasury collateral. The New York Fed publishes it each business day as the volume-weighted median of tri-party, GCF and cleared bilateral repo transactions. Publication began in April 2018. Because it rests on large transaction volumes, it is harder to manipulate than the survey-based LIBOR it replaced. It contains no bank credit premium. Contracts reference it as a daily compounded rate in arrears, as published 30-, 90- and 180-day averages, or as a forward-looking term rate derived from futures.

## Transmission

- → [[Derivatives Markets]] — *benchmark channel*: dollar interest rate swaps and futures reference SOFR.
- → [[Leveraged Loans]] — *floating-rate channel*: loan coupons reset over SOFR.
- → [[Private Credit]] — *floating-rate channel*: direct loans reset over SOFR.
- ← [[Repo Market]] — *rate-formation channel*: repo transactions define the rate.
- ← [[Policy Rate Corridor]] — *interest-rate channel*: administered rates anchor secured overnight rates.
- ← [[Benchmark Transition]] — *benchmark channel*: legacy contracts migrated to SOFR-based fallbacks.

## Public data

[SOFR](https://fred.stlouisfed.org/series/SOFR) · [SOFR30DAYAVG](https://fred.stlouisfed.org/series/SOFR30DAYAVG)

## Sources

- New York Fed, SOFR: https://www.newyorkfed.org/markets/reference-rates/sofr
- Alternative Reference Rates Committee: https://www.newyorkfed.org/arrc
