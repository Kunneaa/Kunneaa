![Nguyen Tran Gia Bao — Business Intelligence, Data Analytics and Data Science](./assets/header.svg)

I’m **Bao**. I build SQL data models and Power BI dashboards for sales, inventory and finance. In Python, I study how choices made during data preparation change the decisions a model supports.

I start with a practical question. **What decision will change when someone sees the numbers?**

### Who should get a retention call?

Imagine a team with 10,000 customers and time for 6,000 calls. I used SQL to compare three thresholds from our telecom churn study and estimate the workload at each one.

[![Estimated calls at thresholds 0.50, 0.47 and 0.31. The 0.47 threshold flags about 3,558 eventual churners within a 6,000-call budget.](./assets/capacity.svg)](https://github.com/Kunneaa/Kunneaa/tree/main/retention)

I’d pilot **0.47**. Compared with 0.50, about **642 extra calls** would put **316 more eventual churners** on the list. The next question is how many would stay because of the call.

**[Read the case study →](https://github.com/Kunneaa/Kunneaa/tree/main/retention)**  ·  [Run the SQL](https://github.com/Kunneaa/Kunneaa/blob/main/retention/capacity.sql)  ·  [Inspect the test results](https://github.com/Kunneaa/Churn-Prediction/blob/main/reports/results/final_test_results.csv)

### Selected projects

| Project | What I worked on |
| --- | --- |
| [Telecom churn](https://github.com/Kunneaa/Churn-Prediction) | Explored **100,000 customer records** and built the preprocessing pipeline. I tested how imputation, encoding, scaling and feature selection affected the models. |
| [Research paper ranking](https://github.com/Kunneaa/data-mining) | Our team combined association rules, clustering and supervised models to prioritize **596 papers** for one researcher. We placed **9th of 28 teams** on the private leaderboard. |
| [Driving risk and path planning](https://github.com/Kunneaa/NMAI) | Linked behavior predictions to a grid of traversal costs to see how an A* planner changes routes in simulated traffic. |
| [Vietnamese video search](https://github.com/Kunneaa/Video-Search-AI-Agent) | Connected text queries to video frames so a user can preview a match and export its timestamp. |

### How I work

- **Business intelligence** · I check the grain of each table and reconcile totals before building Power BI measures on SQL Server data.
- **Data analytics** · I compare cohorts and look for missing values that carry information. In the churn project, customers missing a handset attribute had a higher churn rate, so we tested a missing-value indicator.
- **Data science** · I fit preprocessing inside cross-validation folds and inspect errors by customer segment before recommending a threshold.
