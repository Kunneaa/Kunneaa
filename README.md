# Nguyen Tran Gia Bao

**Business Intelligence & Data Analytics** · SQL Server · Power BI · Python &nbsp; [LinkedIn ↗](https://www.linkedin.com/in/kunne/)

I’m Bao, a Computer Science student at HCMUT. I build reports for sales, finance and inventory teams. Two questions guide my work. Can I trace a number back to the ledger? Would it change if someone refreshed the report twice?

### Selected projects

| Project | What I built and checked |
| --- | --- |
| [ERP reporting](#erp-reporting) | Four Power BI reports with checks against their source ledgers. |
| [Retail forecasting](#retail-forecasting) | A five-page Power BI project that separates observed sales, forecast evaluation and stockout monitoring. |
| [Sales activity](#sales-activity) | A monthly refresh pipeline that handles overlapping exports and time zones. |
| [Trade analytics](#trade-analytics) | Unit normalization and a review process for ambiguous import and export records. |
| [Telecom churn](#telecom-churn) | A configurable feature pipeline for a team machine learning project. |

### ERP reporting

I built separate Power BI reports for sales, inventory, accounts receivable and accounts payable. The reports share definitions for overlapping measures. I added checks against the source ledgers and across reports, so a discrepancy can be traced to the report that introduced it. The project catalog documents 16 implemented content pages across the four files.

### Retail forecasting

My FreshRetailNet-50K project connects a Python batch pipeline to a Power BI semantic model. The report separates what sold from what might have sold during a stockout. For forecast evaluation I keep the forecast origin, target date and evaluation population separate. That keeps totals from different populations out of the same comparison.

### Sales activity

I built a monthly workflow for Zoom call and message exports. It deduplicates overlapping files, rejects conflicting call IDs and assigns calls to the correct Pacific reporting month. Regression tests cover the 25-hour daylight-saving day and a failed refresh that must leave the last usable report intact.

### Trade analytics

Before comparing shipment prices, I check whether the source unit describes a weight or a package count. I built conversion checks and a review path for uncertain product matches. The dashboard tests cover rendering, keyboard navigation and unit labels.

### Telecom churn

In a team project, I handled data exploration, preprocessing, the configurable pipeline, the notebook and feature experiments. I compared imputation, encoding, scaling, dimensionality reduction and feature selection. The team kept a separate holdout for final evaluation.

The checks below cover software behavior. They do not measure business impact or model accuracy. One separate ERP graph snapshot is still under review.

[Review the engineering checks](checks.json) · Source data, internal code and research remain private.
