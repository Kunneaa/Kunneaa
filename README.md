[![Nguyen Tran Gia Bao · Business Intelligence and Data Analytics · SQL Server, Power BI and Python](assets/portfolio.png)](https://kunneaa.github.io/sales-intelligence-lab/)

[**Open my sales dashboard ↗**](https://kunneaa.github.io/sales-intelligence-lab/) &nbsp; · &nbsp; [SQL model](https://github.com/Kunneaa/sales-intelligence-lab/blob/main/model.sql) &nbsp; · &nbsp; [Power BI measures](https://github.com/Kunneaa/sales-intelligence-lab/blob/main/measures.dax) &nbsp; · &nbsp; [LinkedIn](https://www.linkedin.com/in/kunne/)

I’m Bao, a Computer Science student at HCMUT. I build SQL Server models and Power BI reports for sales, inventory and finance. My first check on any dashboard is whether I can trace its numbers back to the original transactions.

### Why did the dashboard show $444,519 too much?

In my [Sales Intelligence Lab](https://github.com/Kunneaa/sales-intelligence-lab), one join turns 2,542 orders into 4,065 lines. Summing the order amounts at that level overstates net sales by **59.3%**. I built a check that stops the report if the totals disagree with the ledger.

Try **Q4 → December**. Gross bookings went up, yet net sales fell. The refund figures explain why. You can change channels and inspect the monthly totals in the browser. All orders are synthetic.

### More decisions you can reproduce

| Question | What I tested |
| --- | --- |
| [Which customers fit a call budget?](https://github.com/Kunneaa/Kunneaa/tree/main/retention) | A SQL window function compares three batches under a 3,200-call limit. |
| [Would last week have predicted this week?](https://github.com/Kunneaa/applied-analytics-demos#would-a-weekly-forecast-have-been-available-in-time) | A seven-day baseline evaluated over three consecutive windows. A test changes future sales to catch leakage. |
| [How many units did the line produce per hour?](https://github.com/Kunneaa/applied-analytics-demos#four-more-checks) | The same shift yields 900 units per scheduled hour and 1,200 per running hour. |
| [Can a backtest find a signal in noise?](https://github.com/Kunneaa/Kunneaa/tree/main/research) | A timing check on synthetic returns turns two of four positive blocks negative. |

The examples use invented inputs. For a quick start, run [the Python scenarios](https://github.com/Kunneaa/applied-analytics-demos) with the standard library.
