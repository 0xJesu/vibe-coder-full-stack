import math
import sys
import unittest
from pathlib import Path

# Make the example directory importable when unittest starts at the repo root.
EXAMPLE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXAMPLE_DIR))

from calculator import add_numbers


class AddNumbersTests(unittest.TestCase):
    def test_adds_integer_inputs(self):
        self.assertEqual(add_numbers(2, 3), 5.0)

    def test_handles_zero_negative_and_fractional_inputs(self):
        self.assertEqual(add_numbers(0, 0), 0.0)
        self.assertEqual(add_numbers(-4, 1.5), -2.5)

    def test_rejects_non_numeric_and_boolean_values(self):
        for bad_value in ("2", True, None):
            with self.subTest(value=bad_value):
                with self.assertRaises(ValueError):
                    add_numbers(bad_value, 1)

    def test_rejects_non_finite_and_unrepresentably_large_values(self):
        for bad_value in (math.inf, -math.inf, math.nan, 10**10000):
            with self.subTest(value_type=type(bad_value).__name__):
                with self.assertRaises(ValueError):
                    add_numbers(bad_value, 1)

    def test_rejects_overflowing_sum(self):
        with self.assertRaises(ValueError):
            add_numbers(1e308, 1e308)


if __name__ == "__main__":
    unittest.main()
