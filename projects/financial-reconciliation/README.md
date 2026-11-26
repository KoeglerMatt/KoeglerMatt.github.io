# Financial Reconciliation & Exception Management

Illustrative data — independent demonstration. All entities, pricing, and figures are fictional.

## Executive summary

Trace independent payment, processor, invoice, settlement, ledger, and partner-payment sources through a complete exception lifecycle.

## Business problem

A matching total can hide duplicates, missing records and offsetting errors. Test key completeness and individual differences before closing the period.

## Methodology

- 60 canonical payments plus one processor-only orphan; source tables deliberately include duplicates, omissions, and amount variances.

- Reconcile each source independently, then assign an owner, due date, evidence reference and next action.

- Use the adjustments log to preserve original values and demonstrate investigation, approval, correction, recheck and closure.

## KPI definitions

- Expected net settlement = gross activity − expected processing fee.

- Each key must exist exactly once in activity and processor reporting. The key union includes source-only orphans.

- Approved corrections are added to the relevant source comparison; proposed corrections remain excluded.

- Closure requires source completeness and all residual monetary differences within $0.01.

- Service revenue posted is compared to the monthly service schedule; transaction payment principal is not company revenue.

## Recommendations

- Recover the missing processor record and reverse the duplicate only after source verification.

- Separate the unsettled payment from confirmed settlement shortages.

- Recheck corrected invoices and ledger entries; retain approval and evidence references.

## Limitations

- One settlement per payment is a teaching simplification. Real settlement batches require a separate many-to-one bridge and cutoff calendar.

- Timing differences require statement evidence. Aggregate absolute differences can overlap and are not a loss estimate.

- Monthly service recognition comparison illustrates completeness only, not a technical accounting opinion.

## Reproduce and inspect

Run `python3 scripts/generate_demos.py` for deterministic synthetic inputs. `scripts/build_workbooks.mjs` authors the Excel files with the artifact-tool runtime. Website code and data-generation scripts are assisted implementation; the portfolio demonstrates spreadsheet and business-analysis methods.

Each workbook retains editable inputs and formulas. The browser dashboard calculates from the same synthetic inputs. The static written recommendations describe the initial dataset; re-evaluate them after changing workbook inputs.

## Files

- [Interactive project](https://koeglermatt.github.io/projects/financial-reconciliation/)

- [Excel model](../../docs/assets/models/financial-reconciliation.xlsx)

- [CSV package](../../docs/assets/data/financial-reconciliation.zip)

- [Data dictionary](../../docs/assets/documentation/data-dictionary.csv)

## Initial findings

October 2026 synthetic reporting period. Re-evaluate these findings after changing inputs.

Records in view: 61.0

Open records: 10.0

Absolute check differences: $909.58

Approved adjustments applied: $9.00

10 of 61 union keys remain open under approved-adjusted comparisons. A primary exception label does not hide the other monetary checks.

The proposed $10 bank correction remains excluded. Absolute check differences can overlap and must not be treated as total financial loss.
