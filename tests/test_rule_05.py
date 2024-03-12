import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_05 import Rule05
class TestRule05(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'sensitive_data_exposed': True}); self.assertIsNotNone(Rule05().evaluate(asset))
