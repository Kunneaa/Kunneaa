"""Two independent teaching examples using invented numbers, Python 3."""
import sqlite3
from contextlib import closing
from contextlib import closing


def sales():
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript("""
            CREATE TABLE orders (id INTEGER PRIMARY KEY, amount INTEGER);
            CREATE TABLE lines (order_id INTEGER, units INTEGER);
            INSERT INTO orders VALUES (11,120), (12,80), (13,120);
            INSERT INTO lines VALUES (11,1), (11,2), (12,1), (13,3);
        """)
        naive = db.execute("""
            SELECT SUM(amount) FROM orders JOIN lines ON id = order_id
        """).fetchone()[0]
        gross, units = db.execute("""
            WITH order_totals AS (
              SELECT order_id, SUM(units) AS qty FROM lines GROUP BY order_id
            )
            SELECT SUM(amount), SUM(COALESCE(qty, 0))
            FROM orders LEFT JOIN order_totals ON id = order_id
        """).fetchone()
        return naive, gross, units


def forecast(history):
    if len(history) < 7:
        raise ValueError("At least one full week is required")
    return history[-7:]


def score(predicted, actual):
    if len(actual) != 7 or len(predicted) != 7:
        raise ValueError("Expected seven daily values")
    errors = [p - a for p, a in zip(predicted, actual)]
    return sum(map(abs, errors)) / 7, sum(errors) / 7


if __name__ == "__main__":
    prior = [42, 49, 46, 55, 72, 91, 68]
    observed = [45, 50, 42, 60, 78, 95, 65]
    print("Joined amount, reconciled amount, units:", sales())
    print("Weekly baseline:", forecast(prior))
    print("Mean absolute error, mean signed error:", score(forecast(prior), observed))
