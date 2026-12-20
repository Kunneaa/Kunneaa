# Can a backtest find a signal in noise?

**Nguyen Tran Gia Bao** · Quantitative research note · Python

I generated 1,010 independent synthetic returns and tested a simple rule. Hold one unit of exposure when the sum of the last ten returns is positive. Otherwise hold zero. I ran the rule twice, moving the information cutoff by just one period.

| Block of 250 observations | Today's return included | Prior data only |
| --- | ---: | ---: |
| 1 | +10.29 | −9.54 |
| 2 | +16.60 | +4.63 |
| 3 | +14.77 | −2.35 |
| 4 | +23.94 | +12.61 |
| **Mean** | **+16.40** | **+1.34** |

Each number is the mean position-weighted log return per period in basis points, rounded for display. The first ten observations initialize the window. The four blocks are consecutive, with no parameter fitting between them.

## Why the first column looks convincing

In the first version, the position earning today's return depends on today's return. A positive move makes it more likely that the model will count that same move. All four blocks look profitable, even though the generator contains no predictive signal.

The second version ends the window at the previous observation. Its block averages change sign. The small positive full-sample average is compatible with ordinary sampling variation. A single run cannot establish a trading edge.

## A check worth keeping

Change an outcome **after** a position should have been fixed, then recompute the position. If it changes, the backtest uses information that would have arrived too late. I included this check at the start, on both sides of a block boundary and at the end of the series.

Run [timing.py](timing.py) with Python 3. It uses only the standard library and a fixed seed.

```sh
python3 timing.py
```

This is a timing test on generated data. It contains no market data, execution assumptions or live performance figures.

[Back to my profile](https://github.com/Kunneaa)
