# Matthew Koegler — Finance & Business Operations

[Live portfolio](https://koeglermatt.github.io/) covering billing, revenue operations, financial reconciliations, partner economics, business intelligence, account performance, and business systems.

## Professional case studies

- PayTrace: eight-month billing workflow rewrite.
- SoundCommerce: revenue-share operations, reconciliation, exception investigation and reporting.
- PartsBase: contribution to CaptivateIQ implementation and validation.
- PayTrace: partner profitability and account-activity reporting.
- PayTrace: budgeting, forecasting and budget-versus-actual analysis support. Sole authorship of the original SG&A workbook is not claimed.
- Deposyt: CRM workflow investigation, process documentation and training proposals. Draft work is identified as such.

## Independent demonstrations

Every new demonstration uses **Illustrative data**. All accounts, partners, processors, prices, financial amounts and records are fictional. These are not employer engagements or personal achievement metrics.

| Project | Working deliverables |
| --- | --- |
| [Customer & Merchant Performance Analytics](projects/customer-merchant-performance/README.md) | 24-month account dataset, segmentation, growth, contribution, retention, dashboard and Excel formulas |
| [Financial Reconciliation & Exception Management](projects/financial-reconciliation/README.md) | Independent source files, union of source keys, duplicate/missing checks, settlement and revenue comparisons, approval log and resolution workflow |
| [Subscription Billing & Revenue Assurance](projects/subscription-revenue-assurance/README.md) | Contract pricing, invoice validation, under/overbilling, refunds/credits, failed-payment receivables and editable forecast |
| [Partner & Reseller Performance Analytics](projects/partner-reseller-performance/README.md) | Residuals, activation commissions, earned-versus-paid reconciliation, missing report revenue, portfolio comparison and forecast |
| [Customer Health, Retention & Lifecycle Analytics](projects/customer-health-lifecycle/README.md) | Explainable heuristic scoring, adoption/activity signals, account-review workflow and contribution-horizon CLV proxy |

Project pages include interactive filters, CSV export of the selected view, Excel downloads, source CSV packages, definitions, methodology, findings and limitations. The [data dictionary](docs/assets/documentation/data-dictionary.csv) describes source fields and joins.

The original residual dashboard, memo, SOP, process diagram and sample workbook are retained under `docs/assets/` and remain labeled illustrative.

## Updating the site

`content.json` owns professional copy, case studies, experience and competencies. `site.css` owns styling. `build.py` generates the homepage, professional and demonstration pages, sitemap and robots file. `projects/catalog.json` owns demonstration copy. `analytics-core.js` owns the browser calculation rules; `analytics.js` presents the controls and results.

For ordinary copy/design edits:

```bash
python3 build.py
python3 scripts/check_site.py
```

To regenerate synthetic inputs and documentation:

```bash
python3 scripts/generate_demos.py
node scripts/document_findings.mjs
python3 build.py
```

The Excel authoring scaffold `scripts/build_workbooks.mjs` requires the provisioned `@oai/artifact-tool` runtime. Run a copy from a writable temporary directory whose `node_modules` points to the runtime-owned modules, using `CODEX_PRIMARY_RUNTIME_NODE` and the absolute repository path as its argument. It exports the five workbooks into `docs/assets/models/` and writes local validation evidence beside the checkout. This dependency is needed only when rebuilding Excel files; GitHub Pages and the Python site build do not need Node packages.

After workbook generation, run `node scripts/validate_models.mjs` to compare calculated results. It reads the generated local workbook-value snapshots. Commit source changes and generated `docs/` files together. GitHub Pages publishes **`main` → `/docs`**. No runtime server, external analytics service or replacement hosting is involved.

Source-table ranges are intentionally fixed to the sample population. Extend all related formulas and refresh the reconciliation key union when adding source records. Financial formulas use cent rounding with a tiny precision guard at floating-point boundaries. Health scores are demonstration heuristics, not churn probabilities. Contribution-horizon values are not statistically estimated customer lifetimes.

## Accuracy and confidentiality

Never add operational trackers, actual financials, merchant identifiers, partner terms, private CRM records, customer information or credentials. Preserve all illustrative labels. Professional cases describe supported responsibilities and outcomes; reconstructed or independent examples must retain their provenance.

Website code and synthetic-data scaffolding were built with implementation assistance. They do not claim advanced programming, SQL, data-science or data-engineering proficiency.

The current resume download was preserved unchanged. See [resume review](RESUME_REVIEW.md), [evidence decisions](IMPLEMENTATION_PLAN.md), and [validation scope](VALIDATION.md) for outstanding verification and checks performed. A Stripe merchant-risk case is held until provenance and publication approval are resolved.

The portfolio is published for professional review. Publication grants no open-source license or permission to reuse personal resume content.
