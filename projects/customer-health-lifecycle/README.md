# Customer Health, Retention & Lifecycle Analytics

Illustrative data — independent demonstration. All entities, pricing, and figures are fictional.

## Executive summary

Combine activity, adoption, service effort and contribution into an explainable account-review workflow.

## Business problem

An account can continue generating revenue while activity declines. Review multiple signals before deciding where customer outreach can help.

## Methodology

- Use latest account-month signals and compare revenue with the preceding month.

- Expose every score driver and threshold in Settings.

- Review account context before proposing retention, adoption or service actions.

## KPI definitions

- Health score starts at 100, subtracts revenue-decline, inactivity, adoption-gap and ticket penalties, then is capped at 0–100.

- The review band uses editable thresholds; zero-revenue accounts are inactive.

- Contribution horizon value = MAX(0, latest monthly contribution) × assumed horizon months. This is a simple CLV proxy, not a lifetime prediction.

- Account retention compares the latest and previous month active cohorts.

## Recommendations

- Validate whether inactive accounts are seasonal, paused or closed before outreach.

- Prioritize declining accounts with meaningful contribution at risk.

- Offer targeted adoption help only after understanding the account context.

## Limitations

- Independent demonstration, not a claim of production customer-success scoring work.

- No causal or predictive churn model, survival analysis, discounting, or empirical lifetime estimate.

- Product count is an adoption indicator, not login telemetry.

## Reproduce and inspect

Run `python3 scripts/generate_demos.py` for deterministic synthetic inputs. `scripts/build_workbooks.mjs` authors the Excel files with the artifact-tool runtime. Website code and data-generation scripts are assisted implementation; the portfolio demonstrates spreadsheet and business-analysis methods.

Each workbook retains editable inputs and formulas. The browser dashboard calculates from the same synthetic inputs. The static written recommendations describe the initial dataset; re-evaluate them after changing workbook inputs.

## Files

- [Interactive project](https://koeglermatt.github.io/projects/customer-health-lifecycle/)

- [Excel model](../../docs/assets/models/customer-health-lifecycle.xlsx)

- [CSV package](../../docs/assets/data/customer-health-lifecycle.zip)

- [Data dictionary](../../docs/assets/documentation/data-dictionary.csv)

## Initial findings

October 2026 synthetic reporting period. Re-evaluate these findings after changing inputs.

Average health score: 60.2

Accounts to review: 2.0

Inactive accounts: 2.0

Account retention: 100.0%

12-month contribution estimate: $20750.88

2 accounts fall below the selected score threshold of 60. Use the underlying signals to choose a next action.

The 12-month contribution estimate assumes the latest monthly contribution persists. It is a simple CLV proxy with no predicted lifetime or churn probability.
