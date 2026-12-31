[![Nguyen Tran Gia Bao · Data Analyst · Business Intelligence, ERP analytics, retail forecasting and data science](assets/portfolio.png)](https://kunneaa.github.io/Kunneaa/)

[**CV (PDF)**](https://kunneaa.github.io/Kunneaa/Bao_Nguyen_Tran_Gia_CV.pdf) · [**Interactive portfolio**](https://kunneaa.github.io/Kunneaa/) · [Tiếng Việt](https://kunneaa.github.io/Kunneaa/?lang=vi) · [LinkedIn](https://www.linkedin.com/in/kunne/) · [WorldQuant Challenge Gold](assets/worldquant-challenge-gold.pdf)

I’m Bao, a **data analyst** and Computer Science student at HCMUT. I use SQL Server, Python and Power BI to reconcile ERP transactions and help sales and finance teams interpret their numbers. My data science projects cover retail forecasting and recommender systems. My first question is usually *what does this number leave out?* A sales total can hide two posting errors. A week of low sales can mean the shelf was empty.

### Selected work

| Question | What I found | Explore |
| --- | --- | --- |
| **Business analytics** · Can the month balance while individual invoices are wrong? | Yes. I check the ledger at both levels. In my SQL example, two offsetting errors leave the total unchanged and both documents get flagged. | [Try it](https://kunneaa.github.io/Kunneaa/#case) · [Run the SQL](examples/sales-to-receivables.sql) |
| **Retail forecasting** · Which model should we use for next week’s sales? | Across 5,000 store–product pairs, LightGBM had **36.19% WAPE** on the held-out week, against 36.97% for ETS and 42.56% for a seasonal naïve forecast. When I gave large misses more weight, the winner changed in two earlier weeks. | [Compare five weeks](https://kunneaa.github.io/Kunneaa/#forecast) |
| **Vietnam–US trade** · Can we compare two supplier prices per pound? | I helped standardize 57,336 customs records from 37 sources. I checked weight units and flagged unclear product descriptions before comparing prices. | [Trace a price](https://kunneaa.github.io/Kunneaa/#trade) |
| **Recommender systems** · Can a screening rule matter if the top 264 papers stay the same? | Our two lists first differed at rank 265. The rule that led locally fell behind on held-out data. I worked on combining five title encoders, screening and prediction checks. | [Reproduce the comparison](https://github.com/Kunneaa/data-mining) · [Results](https://kunneaa.github.io/Kunneaa/#research) |
| **Quantitative research** · How much confidence should I put in the best backtest? | I built Python checks for trading costs, turnover and the number of correlated trials. I reached **Gold Level in the WorldQuant Challenge** in December 2026. | [Research notes](https://kunneaa.github.io/Kunneaa/#quant) · [Certificate](assets/worldquant-challenge-gold.pdf) |

For the retail study I forecast observed sales, including days with stockouts. I calculated the metrics on a subset of Dingdong-Inc’s [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). My [Power BI layout viewer](https://kunneaa.github.io/power-bi-report-map/#page-3) shows how I separated forecast evaluation from stockout monitoring.

### ERP analytics with Microsoft Dynamics NAV

At **2AE Ventures**, a member of D&T Foods Inc., I built **four Power BI reports with 16 pages** for Sales, Inventory, Accounts Receivable and Accounts Payable. I queried Microsoft Dynamics NAV through SQL Server, defined shared KPIs in DAX and automated **13 accounts receivable checks** in Python. These cover month-end balances, aging and weekly changes in overdue invoices.

| Question from the business | How I handled it |
| --- | --- |
| Why do Sales and Finance report different sales totals? | I reconciled invoice lines and credit memos to the customer ledger by posting month. The reconciliation separates non-item charges, tax and cash transactions from credit sales. |
| Which customers should the collections team call first? | I built a worklist that uses outstanding balances and days past due to distinguish reminders, calls and escalations. |
| Can a customer reassignment change last quarter’s results? | I credited sales to the salesperson on the posted document. For collections, I routed open balances to the person currently responsible for the account. |
| How much stock actually moved between warehouses? | A transfer through an in-transit location creates multiple ledger entries. I counted the outbound movement at the source warehouse once, then reconciled stock balances separately. |
| Why does the vendor ledger differ from the general ledger? | I calculated payables as of each month-end, isolated direct general ledger postings and flagged any remaining difference for review. |

I defined reporting metrics for purchasing, logistics and driver operations. I also checked for duplicate keys and unmatched records during refresh. Across reports, I compared shared measures such as open orders and cost of goods sold. Each Power BI report shows the latest reconciliation status.

**[Try the reconciliation](https://kunneaa.github.io/Kunneaa/#case)** and introduce two offsetting errors. The total still matches, but the document check catches both. You can also run the [SQL example](examples/sales-to-receivables.sql) in SQLite or read the [one-page walkthrough](assets/erp-reconciliation.pdf). The example uses fictional data. Company records and internal queries remain private.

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
