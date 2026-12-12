import unittest
from pathlib import Path

from audit_equality import audit, classify


class EqualityTests(unittest.TestCase):
    def test_inclusive_boundaries(self):
        for x in (-10, 0, 10):
            with self.subTest(x=x):
                self.assertEqual(classify(x), "Fair")
        for x in (-20, -11, 11, 20):
            with self.subTest(x=x):
                self.assertEqual(classify(x), "Unfair")
        for x in (-100, -21, 21, 100):
            with self.subTest(x=x):
                self.assertEqual(classify(x), "Highly Discriminative")

    def test_invalid_scores(self):
        for x in (-101, 101, 10.5, None, "4", True, float("nan")):
            with self.subTest(x=x), self.assertRaises(ValueError):
                classify(x)

    def test_deliverable(self):
        path = Path(__file__).resolve().parents[1] / "Task 5 Equality Table Completed.xlsx"
        result = audit(path)
        self.assertGreater(result["checked_rows"], 0)
        for field in ("label_mismatch_rows", "invalid_rows", "duplicate_factory_role_rows"):
            self.assertEqual(result[field], [], field)
