import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from analyze_samples import analyze
from calculate_stock import deficit
from validate_merge_plan import validate_plan
from validate_repo import network_findings, text_findings


def fixture(path):
    return json.loads((ROOT / 'resources' / 'examples' / path).read_text())


class StockTests(unittest.TestCase):
    def test_reserved_and_incoming(self):
        rows = fixture('spares/inventory.json')['items']
        self.assertEqual(deficit(rows[0])['order_quantity'], 6)
        self.assertEqual(deficit(rows[2])['order_quantity'], 0)
    def test_unknown_is_not_zero(self):
        self.assertIsNone(deficit(fixture('spares/inventory.json')['items'][1])['order_quantity'])
    def test_impossible_reservation(self):
        with self.assertRaises(ValueError):
            deficit(dict(site='dc-a', sku='lab-optic', on_hand=2, reserved=3, incoming=0, target=4))


class CounterTests(unittest.TestCase):
    def test_gap_reset_and_rates(self):
        result = analyze(fixture('log-rate/samples.json'))
        self.assertEqual(result['missing_grid_samples_in_observed_window'], 1)
        self.assertEqual(result['reset_or_wrap_intervals'], 1)
        self.assertIsNone(result['intervals'][2]['sent_per_second'])
        self.assertEqual(result['intervals'][0]['sent_per_second'], 500)
        self.assertEqual(result['intervals'][0]['dropped_per_second'], 2)
    def test_duplicate_time_rejected(self):
        data = fixture('log-rate/samples.json'); data['samples'][1]['timestamp'] = data['samples'][0]['timestamp']
        with self.assertRaises(ValueError): analyze(data)
    def test_timezone_required(self):
        data = fixture('log-rate/samples.json'); data['samples'][0]['timestamp'] = '2026-01-01T00:00:00'
        with self.assertRaises(ValueError): analyze(data)
    def test_off_grid_not_false_missing_count(self):
        data = fixture('log-rate/samples.json'); data['samples'] = data['samples'][:2]
        data['samples'][1]['timestamp'] = '2026-01-01T00:06:00Z'
        self.assertTrue(analyze(data)['intervals'][0]['off_grid'])
        self.assertIsNone(analyze(data)['intervals'][0]['missing_grid_samples'])


class MergeTests(unittest.TestCase):
    def test_complete_review_plan(self):
        self.assertEqual(validate_plan(fixture('merge-plan/plan.json'))['review_entries'], 42)
    def test_missing_scope_entry_rejected(self):
        data = fixture('merge-plan/plan.json'); data['steps'].pop()
        with self.assertRaises(ValueError): validate_plan(data)
    def test_bad_dependency_order_rejected(self):
        data = fixture('merge-plan/plan.json'); data['steps'].reverse()
        with self.assertRaises(ValueError): validate_plan(data)


class NetworkTests(unittest.TestCase):
    def test_role_subnets_and_storage_boundaries(self):
        data = fixture('network-intent.json'); self.assertEqual(network_findings(data), [])
        storage = [r for r in data['networks'] if r['project'] == 'P21']
        self.assertEqual(len(storage), 4)
        self.assertEqual(sum(r['gateway'] is not None for r in storage), 2)
    def test_overlap_detected(self):
        data = fixture('network-intent.json'); data['networks'][1]['prefix'] = data['networks'][0]['prefix']
        self.assertIn('overlapping configured example networks', network_findings(data))
    def test_bad_host_membership_detected(self):
        data = fixture('network-intent.json'); data['hosts'][0]['address'] = '10.82.20.88'
        self.assertIn('host outside usable assigned subnet', network_findings(data))
    def test_egress_categories_not_mixed(self):
        data = fixture('egress/normalized-egress.json')
        active = {ip for loc in data['locations'] for ip in loc['active_egress']}
        other = {ip for loc in data['locations'] for ip in loc['other_addresses'].values()}
        self.assertEqual(len(data['locations']), 15); self.assertEqual(len(active), 30)
        self.assertFalse(active & other)
        self.assertTrue(all(x.startswith('203.0.113.') for x in active))
    def test_privacy_detector_rejects_unlisted_address(self):
        self.assertIn('address outside synthetic register', text_findings('.'.join(['10', '200', '1', '5'])))


if __name__ == '__main__': unittest.main()
