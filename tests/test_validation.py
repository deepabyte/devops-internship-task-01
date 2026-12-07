import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from validate_data import validate_csv, validate_rows

class ValidationTests(unittest.TestCase):
    def test_normal_input_passes(self):
        count, errors = validate_csv(ROOT / "data" / "practice-data.csv")
        self.assertEqual(count, 24)
        self.assertEqual(errors, [])

    def test_missing_input_value_fails(self):
        rows = [{"run_id": "RUN-0099", "stage": "processing", "status": "open",
                 "duration_seconds": "", "version": "Version 1"}]
        errors = validate_rows(rows)
        self.assertTrue(any("missing required value: duration_seconds" in e for e in errors))

    def test_constraint_violation_fails(self):
        rows = [{"run_id": "RUN-0098", "stage": "delivered", "status": "open",
                 "duration_seconds": "12", "version": "Version 1"}]
        errors = validate_rows(rows)
        self.assertTrue(any("unsupported stage: delivered" in e for e in errors))

if __name__ == "__main__":
    unittest.main(verbosity=2)
