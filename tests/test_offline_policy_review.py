"""Offline policy-review fixture checks."""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "projects" / "14-panorama-cleanup-scripting"
SPEC = importlib.util.spec_from_file_location("policy_review", CASE / "offline-rule-audit.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

class RuleReviewTests(unittest.TestCase):
    def test_expected_flags(self):
        data = json.loads((CASE / "synthetic-rule-inventory.json").read_text())
        results = {r["id"]: r for r in MOD.review(data)}
        self.assertEqual(set(results), {"demo-broad", "demo-unused"})
        self.assertIn("insufficient-usage-evidence", results["demo-broad"]["flags"])
        self.assertIn("inspection-review", results["demo-broad"]["flags"])
        self.assertEqual(results["demo-unused"]["flags"], ["unused-candidate-owner-review"])
        self.assertTrue(all(r["action"] == "manual-review-only" for r in results.values()))

if __name__ == "__main__":
    unittest.main()
