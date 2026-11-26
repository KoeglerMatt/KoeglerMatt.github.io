# Customer & Merchant Performance Analytics

Illustrative data — independent demonstration. All entities, pricing, and figures are fictional.

## Executive summary

Find growing accounts, declining activity, and margin gaps across a fictional merchant portfolio.

## Business problem

Revenue growth can conceal account attrition and service costs. Compare consistent account cohorts and separate payment volume from company revenue.

## Methodology

- 24 months, November 2024–October 2026; 12 fictional accounts and four partners.

- SUMIFS aggregates monthly account records. Account detail compares current, prior, and prior-year revenue.

- Aggregate average transaction value uses total volume ÷ total transactions; it is not an average of account averages.

## KPI definitions

- Company revenue = monthly fee + volume × service rate + transactions × fee − refunds − credits.

- Contribution = revenue − processor cost − partner earned − support cost.

- MoM and YoY compare the same period length. A zero prior denominator is n.a., not zero growth.

- Retention = accounts active in both periods ÷ accounts active in the prior period. New accounts are excluded from the denominator.

## Recommendations

- Investigate falling volume before offering discounts.

- Compare service effort and margin before expanding low-contribution accounts.

- Use inactivity and adoption signals to prioritize account outreach.

## Limitations

- Contribution is a modeled operating measure before fixed overhead, taxes, and financing.

- Small synthetic population demonstrates method and does not establish market behavior.

## Reproduce and inspect

Run `python3 scripts/generate_demos.py` for deterministic synthetic inputs. `scripts/build_workbooks.mjs` authors the Excel files with the artifact-tool runtime. Website code and data-generation scripts are assisted implementation; the portfolio demonstrates spreadsheet and business-analysis methods.

Each workbook retains editable inputs and formulas. The browser dashboard calculates from the same synthetic inputs. The static written recommendations describe the initial dataset; re-evaluate them after changing workbook inputs.

## Files

- [Interactive project](https://koeglermatt.github.io/projects/customer-merchant-performance/)

- [Excel model](../../docs/assets/models/customer-merchant-performance.xlsx)

- [CSV package](../../docs/assets/data/customer-merchant-performance.zip)

- [Data dictionary](../../docs/assets/documentation/data-dictionary.csv)

## Initial findings

October 2026 synthetic reporting period. Re-evaluate these findings after changing inputs.

Company revenue: $3643.91

Contribution: $1729.24

Payment volume: $822942.00

Transactions: 8697.0

Average transaction: $94.62

Revenue MoM: -1.7%

Revenue YoY: -15.6%

Account retention: 100.0%

2 accounts are inactive in this selection. Confirm whether activity is paused, seasonal, or closed.

2 accounts have revenue down more than 10% from the prior month. Investigate the account and billing context before proposing action.
