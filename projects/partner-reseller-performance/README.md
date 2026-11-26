# Partner & Reseller Performance Analytics

Illustrative data — independent demonstration. All entities, pricing, and figures are fictional.

## Executive summary

Compare partner portfolios, calculate residual compensation, and reconcile paid amounts to earned amounts.

## Business problem

Partner-generated revenue, residual entitlements and payment activity need a common period and merchant mapping.

## Methodology

- Aggregate the same account-month inputs to four partner portfolios.

- Keep a mock payment-file amount independent of the entitlement formula.

- Use a three-month average and editable growth rate for the live next-month forecast.

## KPI definitions

- Residual earned = MAX(0, service revenue − processor cost) × fictional partner share.

- Payout gap = earned − paid. Positive is unpaid; negative is overpaid.

- Revenue report gap = internally calculated revenue − independently supplied reported revenue.

- Retained margin = revenue − processor cost − partner compensation; account support cost is excluded from this measure.

## Recommendations

- Review each payout gap against payment dates and approvals before adjusting payments.

- Request missing processor detail and trace reporting gaps to account records.

- Compare partner growth with retained margin before changing commercial terms.

## Limitations

- Earned compensation includes residuals plus $12 per new activation. Fictional share agreements do not represent any employer or partner terms.

- A report gap is an investigation item, not proof of missing cash or a realized loss.

## Reproduce and inspect

Run `python3 scripts/generate_demos.py` for deterministic synthetic inputs. `scripts/build_workbooks.mjs` authors the Excel files with the artifact-tool runtime. Website code and data-generation scripts are assisted implementation; the portfolio demonstrates spreadsheet and business-analysis methods.

Each workbook retains editable inputs and formulas. The browser dashboard calculates from the same synthetic inputs. The static written recommendations describe the initial dataset; re-evaluate them after changing workbook inputs.

## Files

- [Interactive project](https://koeglermatt.github.io/projects/partner-reseller-performance/)

- [Excel model](../../docs/assets/models/partner-reseller-performance.xlsx)

- [CSV package](../../docs/assets/data/partner-reseller-performance.zip)

- [Data dictionary](../../docs/assets/documentation/data-dictionary.csv)

## Initial findings

October 2026 synthetic reporting period. Re-evaluate these findings after changing inputs.

Partner revenue: $3643.91

Earned compensation: $557.02

Paid compensation: $512.02

Earned less paid: $45.00

Reported revenue gap: $70.00

Retained margin: $1964.24

Next-month forecast: $3738.72

1 partner payouts need investigation in this period. Check timing and approval records before adjusting.

1 partner reports differ from account-level revenue. A reporting gap alone does not establish missing cash.
