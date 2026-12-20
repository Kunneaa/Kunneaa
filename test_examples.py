import io
import runpy
import sqlite3
import unittest
from contextlib import closing, redirect_stdout
from pathlib import Path

from operations.demo import forecast, sales, score
from research.timing import audit, positions


class Examples(unittest.TestCase):
    def test_cli(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            runpy.run_path("operations/demo.py", run_name="__main__")
            runpy.run_path("research/timing.py", run_name="__main__")
        self.assertIn("440, 320, 7", buf.getvalue())
        self.assertIn("Prior period", buf.getvalue())

    def test_sql(self):
        sql = Path("retention/capacity.sql").read_text()
        with closing(sqlite3.connect(":memory:")) as db:
            for limit, choice in [(1199, []), (1200, [0.8]), (3200, [0.6]), (5400, [0.4])]:
                rows = db.execute(sql.replace("3200", str(limit))).fetchall()
                self.assertEqual([row[0] for row in rows if row[-1] == "Pilot"], choice)

    def test_reports(self):
        self.assertEqual(sales(), (440, 320, 7))
        self.assertEqual(forecast(list(range(8))), list(range(1, 8)))
        self.assertEqual(score([1] * 7, [2] * 7), (1, -1))
        with self.assertRaises(ValueError):
            score([], [])
        with self.assertRaises(ValueError):
            forecast([1])

    def test_timing(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            audit()
        self.assertEqual([row.split()[-1] for row in buf.getvalue().splitlines()[1:]],
                         ["-9.54", "4.63", "-2.35", "12.61"])
        self.assertEqual(positions([0] * 10 + [1], 1), [0])
        self.assertEqual(positions([0] * 10 + [1], 0), [1])
