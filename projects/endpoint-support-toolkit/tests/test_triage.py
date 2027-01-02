import unittest
from triage import analyze, render

class TriageTests(unittest.TestCase):
    def status(self, data, check):
        return next(f['status'] for f in analyze(data) if f['check']==check)
    def test_disk_threshold(self):
        for value, expected in [(0,'high'),(5,'warning'),(15,'pass'),(100,'pass')]:
            self.assertEqual(self.status({'disk_free_pct':value},'disk_free_pct'),expected)
    def test_memory(self):
        self.assertEqual(self.status({'memory_used_pct':90},'memory_used_pct'),'warning')
    def test_false_dns(self):
        self.assertEqual(self.status({'dns_ok':False},'dns_ok'),'warning')
    def test_missing(self):
        self.assertEqual(self.status({},'dns_ok'),'unknown')
    def test_invalid(self):
        for value in [True,-1,101,'5',float('nan')]:
            self.assertEqual(self.status({'disk_free_pct':value},'disk_free_pct'),'unknown')
    def test_vpn_optional(self):
        self.assertNotIn('vpn_connected',[f['check'] for f in analyze({})])
    def test_vpn_required(self):
        self.assertEqual(self.status({'vpn_required':True},'vpn_connected'),'unknown')
    def test_privacy(self):
        self.assertNotIn('secret-host',render(analyze({'hostname':'secret-host','dns_ok':'secret-host'})))
    def test_invalid_snapshot(self):
        with self.assertRaises(ValueError): analyze([])
    def test_high_first(self):
        self.assertLess(render(analyze({'disk_free_pct':1})).index('HIGH'),render(analyze({'disk_free_pct':1})).index('UNKNOWN'))
