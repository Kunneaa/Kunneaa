[![Nguyen Tran Gia Bao · ERP and data analytics · Dynamics NAV, SQL Server, Power BI and Python](assets/portfolio.png)](https://kunneaa.github.io/Kunneaa/)

[**Interactive portfolio**](https://kunneaa.github.io/Kunneaa/) · [Tiếng Việt](https://kunneaa.github.io/Kunneaa/?lang=vi) · [ERP case study (PDF)](assets/erp-reconciliation.pdf) · [SQL example](examples/sales-to-receivables.sql) · [LinkedIn](https://www.linkedin.com/in/kunne/)

I’m Bao, a Computer Science student at HCMUT. One question runs through my ERP work. **How can two reports disagree when both are right?** I work with SQL Server, Python and Power BI to trace the difference back to the transactions and the rules each team uses.

### ERP analytics with Microsoft Dynamics NAV

I built **four Power BI reports with 16 pages** for Sales, Inventory, Accounts Receivable and Accounts Payable. I wrote SQL queries against read-only ERP data, built shared KPI definitions and added Python checks that compare each report with its source ledgers.

| Question from the business | How I handled it |
| --- | --- |
| Why do Sales and Finance report different sales totals? | I reconciled invoice lines and credit memos to the customer ledger by posting month. The reconciliation separates non-item charges, tax and cash transactions from credit sales. |
| Can a customer reassignment change last quarter’s results? | I credited sales to the salesperson on the posted document. For collections, I routed open balances to the person currently responsible for the account. |
| How much stock actually moved between warehouses? | A transfer through an in-transit location creates multiple ledger entries. I counted the outbound movement at the source warehouse once, then reconciled stock balances separately. |
| Why does the vendor ledger differ from the general ledger? | I calculated payables as of each month-end, isolated direct general ledger postings and flagged any remaining difference for review. |

I also checked for duplicate keys and unmatched records during refresh. Across reports, I compared shared measures such as open orders and cost of goods sold. Each Power BI report shows the latest reconciliation status.

**[Try the reconciliation](https://kunneaa.github.io/Kunneaa/#case)** and introduce two offsetting errors. The total still matches, but the document check catches both. You can also run the [SQL example](examples/sales-to-receivables.sql) in SQLite or read the [one-page walkthrough](assets/erp-reconciliation.pdf). The example uses fictional data. Company records and internal queries remain private.

### Other analytics projects

- **[Retail forecasting](https://kunneaa.github.io/power-bi-report-map/#page-3)** · I separated seven-day forecast evaluation from stockout monitoring so that a day with limited supply is visible when reviewing sales. My [layout extractor](https://github.com/Kunneaa/power-bi-report-map) maps 56 components across five Power BI pages.
- **[Personalized paper recommendation](https://github.com/Kunneaa/data-mining)** · Can a screening rule change the result even if the top recommendations stay the same? I worked on averaging five title encoders, the Science screening rule and prediction checks. Our two lists of 346 papers agreed through rank 264, yet the stronger method on local data fell behind on the held-out split. [Compare the two lists](https://kunneaa.github.io/Kunneaa/#research).
- **Quantitative research** · I reached **Gold Level in the WorldQuant Challenge** on WorldQuant BRAIN in December 2026. [View my certificate](assets/worldquant-challenge-gold.pdf).

<details>
<summary>More projects and engineering checks</summary>

### Engineering checks

I tested how the sales activity pipeline handles overlapping exports, how the trade analytics workflow handles incompatible units, and when the telecom churn pipeline reports holdout metrics. These are local software test results from December 2026. Coverage measures code exercised by tests.

| Project | Passing tests | Coverage |
| --- | ---: | ---: |
| ERP reporting | 985 | 97.82% |
| Retail forecasting | 795 | 93.58% |
| Sales activity | 343 | 98.08% |
| Trade analytics | 1,856 | 93.19% |
| Telecom churn | 95 | 99.25% |

[Check summary](checks.json) · [Five test cases](Engineering-checks.md) · [Vietnamese video search](https://github.com/Kunneaa/vietnamese-video-search) · [Risk-aware path planning](https://github.com/Kunneaa/risk-aware-path-planning)

</details>
