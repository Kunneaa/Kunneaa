[![Nguyen Tran Gia Bao · Business Intelligence and Data Analytics · Original Power BI overview layout](assets/portfolio.png)](https://kunneaa.github.io/power-bi-report-map/)

[**Explore my Power BI report ↗**](https://kunneaa.github.io/power-bi-report-map/) &nbsp; · &nbsp; [Layout extractor](https://github.com/Kunneaa/power-bi-report-map) &nbsp; · &nbsp; [Engineering checks](#engineering-checks) &nbsp; · &nbsp; [LinkedIn](https://www.linkedin.com/in/kunne/)

I’m Bao, a Computer Science student at HCMUT. I build SQL Server models, Power BI reports and Python pipelines for sales, inventory and finance. I want to know whether a number ties back to the ledger and whether it stays the same after a second refresh.

### Inside a five-page retail report

[Open the forecast page](https://kunneaa.github.io/power-bi-report-map/#page-3) and inspect the filters above the chart. They keep the forecast origin, target population and model comparison in context. The viewer maps **56 components** from my original Power BI project. It shows the layout and the reasoning behind it while keeping the data and formulas private.

### Selected projects

| Project | What I built and checked |
| --- | --- |
| [ERP reporting](#erp-reporting) | Four Power BI reports with checks against their source ledgers. |
| [Retail forecasting](#retail-forecasting) | A five-page Power BI project that separates observed sales, forecast evaluation and stockout monitoring. |
| [Sales activity](#sales-activity) | A monthly refresh pipeline that handles overlapping exports and time zones. |
| [Trade analytics](#trade-analytics) | Unit normalization and a review process for ambiguous import and export records. |
| [Telecom churn](#telecom-churn) | A configurable feature pipeline for a team machine learning project. |

### Code you can open

The repositories behind the projects above are private. These four are public.

| Repository | What it does |
| --- | --- |
| [Paper reading priority](https://github.com/Kunneaa/data-mining) | Ranks 596 papers for one researcher with association rules, clustering and supervised learning. Our team placed 9th of 28. |
| [Vietnamese video search](https://github.com/Kunneaa/vietnamese-video-search) | Finds video frames from Vietnamese text and keeps the subtitle timing. Built with FAISS, FastAPI and React. |
| [Risk-aware path planning](https://github.com/Kunneaa/risk-aware-path-planning) | Shows how predicted driving behavior changes a risk map and the path an A* planner chooses in simulation. |
| [Power BI report map](https://github.com/Kunneaa/power-bi-report-map) | Extracts the layout of my retail report into an interactive page. |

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

### Engineering checks

I ran the test suites on local checkouts. The figures below measure software test coverage, so they say nothing about sales performance or forecast accuracy.

| Project | Passing tests | Coverage |
| --- | ---: | ---: |
| ERP reporting | 985 | 97.82% |
| Retail forecasting | 795 | 93.58% |
| Sales activity | 343 | 98.08% |
| Trade analytics | 1,856 | 93.19% |
| Telecom churn | 95 | 99.25% |

[Check summary](checks.json) · [Public report viewer tests](https://github.com/Kunneaa/power-bi-report-map/actions)

[Read five test cases from my projects](Engineering-checks.md) · How I checked holdout reporting, subtitle matching, catalog updates, path costs and physics answers.
