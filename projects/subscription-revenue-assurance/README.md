# Subscription Billing & Revenue Assurance

Illustrative data — independent demonstration. All entities, pricing, and figures are fictional.

## Executive summary

Validate pricing and invoices, distinguish underbilling from unpaid receivables, and forecast service revenue.

## Business problem

Contracted monthly and transaction pricing must reconcile to invoices, refunds, cash, and outstanding receivables.

## Methodology

- 288 account-month invoices use the same fictional activity as the performance model.

- Compare expected pricing to actual invoiced charges; reconcile cash separately.

- Three forecast months apply an editable growth assumption to recent expected net revenue.

## KPI definitions

- Expected gross = monthly fee + volume × contracted rate + transactions × contracted fee.

- Invoice variance = invoiced gross − expected gross. Underbilling and overbilling are reported separately.

- Receivable = invoiced gross − refunds − credits − cash received.

- Expected net revenue = expected gross − refunds − credits. Refunds and valid credits are not automatically revenue leakage.

## Recommendations

- Correct recurring rate configuration before the next invoice run.

- Route failed payments to collections and customer communication.

- Validate refunds and credits before treating differences as leakage.

## Limitations

- Simple monthly service delivery is assumed. This is billing validation, not an ASC 606 compliance conclusion.

- Underbilling is potential recoverable revenue subject to contract review. Failed payments may still be collected.

## Reproduce and inspect

Run `python3 scripts/generate_demos.py` for deterministic synthetic inputs. `scripts/build_workbooks.mjs` authors the Excel files with the artifact-tool runtime. Website code and data-generation scripts are assisted implementation; the portfolio demonstrates spreadsheet and business-analysis methods.

Each workbook retains editable inputs and formulas. The browser dashboard calculates from the same synthetic inputs. The static written recommendations describe the initial dataset; re-evaluate them after changing workbook inputs.

## Files

- [Interactive project](https://koeglermatt.github.io/projects/subscription-revenue-assurance/)

- [Excel model](../../docs/assets/models/subscription-revenue-assurance.xlsx)

- [CSV package](../../docs/assets/data/subscription-revenue-assurance.zip)

- [Data dictionary](../../docs/assets/documentation/data-dictionary.csv)

## Initial findings

October 2026 synthetic reporting period. Re-evaluate these findings after changing inputs.

Expected gross: $3648.91

Underbilling: $30.00

Overbilling: $0.00

Open receivable: $52.99

Refunds & credits: $5.00

Cash received: $3560.92

Expected net revenue: $3643.91

Next-month forecast: $3738.72

2 invoices are below fictional contracted pricing. Validate the configuration before correction.

1 failed-payment records require collections review. Receivables and pricing leakage are separate measures. The forecast assumes 1.5% monthly growth.
