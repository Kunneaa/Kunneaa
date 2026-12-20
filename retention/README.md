# Which customers fit a call budget?

A fictional retention team can make **3,200 calls**. It receives three nested lists, one for each score threshold. The team can work one whole list. The goal is to identify as many eventual churners as possible within the limit.

| Score cutoff | Required calls | Eventual churners flagged | Capacity left |
| ---: | ---: | ---: | ---: |
| 0.80 | 1,200 | 860 | 2,000 |
| **0.60** | **3,000** | **1,810** | **200** |
| 0.40 | 5,400 | 2,650 | −2,200 |

Choose **0.60**. It identifies 950 more eventual churners than 0.80. Taking only the highest-scoring 3,200 people might work better if individual scores were available. Measuring whether outreach changes retention would require a separate holdout.

The SQL file contains three invented score bands. It computes the cumulative lists before ranking feasible policies. Change the limit to 1,199 to see the case where no complete list fits.

```sh
sqlite3 -header -column :memory: < capacity.sql
```

[SQL](capacity.sql) · [Python version](https://github.com/Kunneaa/applied-analytics-demos) · [Profile](https://github.com/Kunneaa)
