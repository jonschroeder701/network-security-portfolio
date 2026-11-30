"""Unit tests for independently authored offline examples."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "projects"
LOG = ROOT / "24-panorama-logging-recovery"
PAIR = ROOT / "42-nexus-issu-program"

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

logging_lab = load("logging_lab", LOG / "analyze-counters.py")
pair_lab = load("pair_lab", PAIR / "check-readiness.py")

class LoggingTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((LOG / "counter-fixture.json").read_text())
    def test_aligned_interval(self):
        report = logging_lab.analyze(self.data)
        self.assertEqual(report["rates_per_second"], {"intake": 60, "sent": 50, "dropped": 7.5, "received": 48})
        self.assertEqual(report["queue_delta"], 50)
        self.assertEqual(report["simplified_accounting_residual"], 0)
        self.assertEqual(report["sender_minus_receiver"], 40)
    def test_reset(self):
        self.data["sender"]["end"]["epoch"] = "new"
        with self.assertRaises(ValueError):
            logging_lab.analyze(self.data)
    def test_misaligned_window(self):
        self.data["receiver"]["end"]["time_s"] = 21
        with self.assertRaises(ValueError):
            logging_lab.analyze(self.data)
    def test_declining_counter(self):
        self.data["sender"]["end"]["sent"] = 1
        with self.assertRaises(ValueError):
            logging_lab.analyze(self.data)
    def test_invalid_counter(self):
        self.data["sender"]["end"]["intake"] = True
        with self.assertRaises(ValueError):
            logging_lab.analyze(self.data)

class PairTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((PAIR / "pair-fixture.json").read_text())
    def test_hold_and_baseline_exception(self):
        result = pair_lab.review(self.data)
        self.assertEqual(result["decision"], "HOLD")
        self.assertEqual(result["failed_or_unknown_checks"], ["keepalive_healthy"])
        self.assertEqual(result["new_channel_regressions"], ["pc103"])
        self.assertEqual(result["unchanged_baseline_down"], ["pc102"])
    def test_missing_channel(self):
        self.data["candidate_channels"].pop("pc101")
        self.assertIn("pc101", pair_lab.review(self.data)["missing_channel_observations"])
    def test_pass_is_not_authorization(self):
        self.data["checks"]["keepalive_healthy"] = True
        self.data["candidate_channels"]["pc103"] = "up"
        self.assertEqual(pair_lab.review(self.data)["decision"], "REVIEW-REQUIRED")

if __name__ == "__main__":
    unittest.main()
