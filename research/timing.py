"""Point-in-time audit with synthetic log returns. Nguyen Tran Gia Bao."""

from random import Random
from statistics import mean

LOOKBACK, PERIODS, FOLD = 10, 1_010, 250


def positions(returns, lag):
    return [int(sum(returns[t-LOOKBACK+1-lag:t+1-lag]) > 0)
            for t in range(LOOKBACK, len(returns))]


def audit():
    rng = Random(42)
    # Symmetric, bounded noise with no predictive structure.
    returns = [0.02 * (2 * rng.random() - 1) for _ in range(PERIODS)]
    same, prior = (positions(returns, lag) for lag in (0, 1))
    assert len(prior) == 4 * FOLD
    # Changing today's outcome must leave today's position unchanged.
    for t in (LOOKBACK, 259, 260, PERIODS - 1):
        altered = returns.copy()
        altered[t] = 1 if not prior[t-LOOKBACK] else -1
        assert positions(altered, 1)[t-LOOKBACK] == prior[t-LOOKBACK]
    print("Block     Same period    Prior period")
    for i in range(0, len(prior), FOLD):
        gains = [1e4 * mean(p[t] * returns[LOOKBACK+t] for t in range(i, i + FOLD))
                 for p in (same, prior)]
        print(f"{i//FOLD + 1:>5} {gains[0]:>14.2f} {gains[1]:>15.2f}")


if __name__ == "__main__":
    audit()
