[![Nguyen Tran Gia Bao · Data Analyst · Business Intelligence, ERP analytics, retail forecasting and data science](assets/portfolio.png)](https://kunneaa.github.io/Kunneaa/)

[**CV (PDF)**](https://kunneaa.github.io/Kunneaa/Bao_Nguyen_Tran_Gia_CV.pdf) · [**Interactive portfolio**](https://kunneaa.github.io/Kunneaa/) · [Tiếng Việt](https://kunneaa.github.io/Kunneaa/?lang=vi) · [LinkedIn](https://www.linkedin.com/in/kunne/) · [WorldQuant Challenge Gold](assets/worldquant-challenge-gold.pdf)

I’m Bao, a **data analyst** and Computer Science student at HCMUT. I use SQL Server, Power BI and Python to answer questions like *Why do Sales and Finance disagree?* and *Did sales fall because the shelf was empty?*

### Selected work

| Project | Finding | Evidence |
| --- | --- | --- |
| **ERP reconciliation** | An invoice error and a credit memo error can cancel out. My SQL check catches both even when the monthly total matches. | [Try it](https://kunneaa.github.io/Kunneaa/#case) · [SQL](examples/sales-to-receivables.sql) |
| **Retail forecasting** | For 5,000 store–product pairs, LightGBM achieved **36.19% WAPE** on the held-out week. ETS reached 36.97% and a seasonal naïve forecast reached 42.56%. | [Compare forecasts](https://kunneaa.github.io/Kunneaa/#forecast) · [Power BI layout](https://kunneaa.github.io/power-bi-report-map/#page-3) |
| **Vietnam–US trade** | I helped standardize 57,336 records from 37 sources. Of these, 15,091 covered Vietnam–US trade. I checked weight units before comparing supplier prices. | [Trace a price](https://kunneaa.github.io/Kunneaa/#trade) |
| **Paper recommendations** | I led a five-person study of 596 papers. Two screening rules agreed through rank 264, but the winner changed on held-out data. | [Research and code](https://github.com/Kunneaa/data-mining) · [Results](https://kunneaa.github.io/Kunneaa/#research) |
| **Quantitative research** | I tested how trading costs, turnover and repeated trials affect backtests. I earned **WorldQuant Challenge Gold** in December 2026. | [Research notes](https://kunneaa.github.io/Kunneaa/#quant) · [Certificate](assets/worldquant-challenge-gold.pdf) |

I forecast observed sales, including days with stockouts, on a subset of Dingdong-Inc’s [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).

### ERP analytics with Microsoft Dynamics NAV

At **2AE Ventures**, I built **four Power BI reports with 16 core pages** for sales, inventory, receivables and payables. I queried Microsoft Dynamics NAV through SQL Server, defined KPIs in DAX and automated **13 receivables checks** in Python. My work also covered purchasing, logistics and driver operations.

| Business question | How I handled it |
| --- | --- |
| Why do sales totals differ? | I reconciled invoices and credit memos with the customer ledger, separating freight, tax and cash transactions. |
| Who should collections call first? | I ranked overdue accounts by balance and days past due. Sales stayed with the original rep. Open balances went to the current account owner. |
| Did the warehouse ship the same stock twice? | I counted outbound transfers once at the source and reconciled balances separately to avoid counting in-transit entries twice. |
| Why do the payables and general ledgers disagree? | I reconstructed month-end balances and isolated direct postings to the general ledger. |

[Read the one-page walkthrough](assets/erp-reconciliation.pdf). The SQL example uses fictional transactions. Company data and internal queries stay private.

<details>
<summary>More projects and engineering checks</summary>

### Engineering checks

Local test results from December 2026. Coverage measures the share of code exercised by each suite.

| Project | Passing tests | Coverage |
| --- | ---: | ---: |
| ERP reporting | 1,019 | 97.89% |
| Retail forecasting | 795 | 93.58% |
| Sales activity | 343 | 98.08% |
| Trade analytics | 1,856 | 93.19% |
| Telecom churn | 95 | 99.25% |

[Check summary](checks.json) · [Five test cases](Engineering-checks.md) · [Vietnamese video search](https://github.com/Kunneaa/vietnamese-video-search) · [Risk-aware path planning](https://github.com/Kunneaa/risk-aware-path-planning)

</details>
