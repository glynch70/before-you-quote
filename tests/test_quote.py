import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/before-you-quote/scripts/quote.py"


class QuoteTests(unittest.TestCase):
    def run_quote(self, rate, costs, fee, *hours, invalid=False):
        args = ["--rate", rate, "--costs", costs, "--fee", fee, "--hours", *hours]
        result = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)],
                                capture_output=True, text=True, timeout=5)
        if invalid:
            self.assertEqual(result.returncode, 2, result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return {key: Decimal(value) for key, value in
                (line.split(": ") for line in result.stdout.splitlines())}

    def test_two_films(self):
        result = self.run_quote(60, 30, 300, 1, 2, 1.5, 1.5)
        self.assertEqual(result["Target fee"], 390)
        self.assertEqual(result["Shortfall"], 90)
        self.assertEqual(result["Effective rate per hour"], 45)

    def test_reduced_scope(self):
        result = self.run_quote(60, 30, 300, 1, 2, 1.5)
        self.assertEqual(result["Target fee"], 300)
        self.assertEqual(result["Effective rate per hour"], 60)

    def test_higher_costs(self):
        result = self.run_quote(60, 60, 300, 4.5)
        self.assertEqual(result["Shortfall"], 30)
        self.assertEqual(result["Affordable hours (rounded down)"], 4)

    def test_expenses_exceed_fee(self):
        result = self.run_quote(50, 80, 60, 2)
        self.assertEqual(result["Effective rate per hour"], -10)
        self.assertEqual(result["Affordable hours (rounded down)"], 0)
        self.assertEqual(result["Uncovered expenses"], 20)

    def test_capacity_rounds_down(self):
        result = self.run_quote(60, 0, 100, 1)
        self.assertEqual(result["Affordable hours (rounded down)"], Decimal("1.66"))
        self.assertEqual(result["Shortfall"], 0)

    def test_large_valid_project(self):
        result = self.run_quote(10**12, 0, 0, 10**12, 10**12)
        self.assertEqual(result["Target fee"], 2 * 10**24)

    def test_extra_only(self):
        result = self.run_quote(65, 0, 130, 2)
        self.assertEqual(result["Target fee"], 130)
        self.assertEqual(result["Shortfall"], 0)

    def test_invalid_figures(self):
        for args in [(0, 0, 10, 1), (10, 0, 10, 0), (10, -1, 10, 1),
                     (10, 0, "NaN", 1), (10, 0, 10, -1, 2), (10, 0, 10, "abc")]:
            with self.subTest(args=args):
                self.run_quote(*args, invalid=True)
