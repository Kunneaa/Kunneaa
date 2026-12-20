# Who makes the retention call list?

**Nguyen Tran Gia Bao** · Business intelligence case study · SQL and classification metrics

A telecom team can make **6,000 calls** to a pool of **10,000 customers**. Which of three tested LightGBM thresholds would identify the most customers who eventually churn, within that limit?

I would pilot **0.47**. It uses about **5,723 calls** and flags an estimated **3,558 eventual churners**. That leaves a buffer of 277 calls. I would use the buffer to absorb day-to-day changes in volume.

![Three thresholds need an estimated 5,081, 5,723 and 8,361 calls. Only the first two fit the 6,000-call limit.](../assets/capacity.svg)

| Threshold | Precision | Recall | Calls | Churners flagged | False positives | Spare capacity |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.50 | 63.81% | 65.42% | 5,081 | 3,242 | 1,839 | 919 |
| **0.47** | **62.18%** | **71.80%** | **5,723** | **3,558** | **2,164** | **277** |
| 0.31 | 54.82% | 92.48% | 8,361 | 4,583 | 3,777 | −2,361 |

## What changes the decision?

Moving from 0.50 to 0.47 adds roughly **642 calls** to find **316 more eventual churners**. The lowest threshold has the highest recall, but its full list exceeds capacity by about 39%. With individual scores available, I would also compare a list of the top 6,000 customers against the two feasible thresholds.

The figures describe who gets flagged. To measure whether the calls actually keep customers, I would randomly hold out part of the eligible group and compare churn over the same follow-up period. The business metric would be incremental retained margin after call and offer costs.

## Reproduce the calculation

Run the [SQLite query](capacity.sql) from this directory. It uses a single set of aggregate metrics and needs no customer records.

```sh
sqlite3 -header -column :memory: < capacity.sql
```

- The sample has a churn share of **49.56%**, taken from the precision of the always-positive baseline. Expected churners flagged equal cohort size × churn share × recall. Divide by precision to estimate calls, assuming one call per flagged customer.
- Each row represents a different policy applied to the same customers. Compare the rows individually. The SQL ranks feasible thresholds by expected churners identified and rounds only for display. Rounded columns can differ by one when added together.
- The 10,000 customers and 6,000 calls are scenario assumptions. Our team evaluated the model on a separate 20,000-row holdout. A live customer base may have a very different churn rate. Before rollout, measure precision and call volume again on a recent cohort.

I built this scenario from our team's [test metrics](https://github.com/Kunneaa/telecom-churn-prediction/blob/b5d7a652bb720636b2de09877ed22995cb736ed7/reports/results/final_test_results.csv) and [model report](https://github.com/Kunneaa/telecom-churn-prediction/blob/b5d7a652bb720636b2de09877ed22995cb736ed7/reports/report.md). In the original project, my work covered data exploration, preprocessing, the configurable pipeline and experiments on feature preparation.

[Back to my profile](https://github.com/Kunneaa)
