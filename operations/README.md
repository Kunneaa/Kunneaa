# Two checks before a dashboard goes live

**Nguyen Tran Gia Bao** · SQL Server · Power BI · Python

These miniature examples illustrate questions from my reporting and retail forecasting work. I wrote both from scratch with invented numbers. Run [demo.py](demo.py) with Python 3. It uses an in-memory SQLite database and no external packages.

## Sales reconciliation

The dashboard shows **440** in sales. The order ledger shows **320**. Which figure should go into the monthly report?

| Order | Amount on the order | Units on each line | Amount after a direct join |
| --- | ---: | --- | ---: |
| 11 | 120 | 1 and 2 | 240 |
| 12 | 80 | 1 | 80 |
| 13 | 120 | 3 | 120 |
| **Total** | **320** | **7 units** | **440** |

The join repeats the first order once for each line. Summing distinct amounts also fails because two orders legitimately share a price. I aggregate the lines to one row per order before joining. In Power BI I keep orders and lines at their own grain and relate them through the unique order ID.

```dax
Booked Sales = SUM ( Orders[Amount] )
Units Ordered = SUM ( Lines[Units] )
```

These are order-level bookings and ordered units. The example does not model returns, fulfillment or revenue recognition. A report broken down by product would need a line-level amount or an allocation rule.

## Seven-day forecast

A simple baseline copies sales from the same weekday last week. It only reads the previous seven observations. I keep the next seven separate until scoring.

| Units | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Forecast | 42 | 49 | 46 | 55 | 72 | 91 | 68 |
| Observed | 45 | 50 | 42 | 60 | 78 | 95 | 65 |
| Forecast minus observed | −3 | −1 | +4 | −5 | −6 | −4 | +3 |

The forecast missed by **3.71 units per day** on average in absolute terms. Its signed error was **−1.71 units per day**. I would look at several more forecast windows before changing replenishment. A single week cannot distinguish a persistent bias from a one-off jump in demand.

[Run both examples](demo.py) · [Back to my profile](https://github.com/Kunneaa)
