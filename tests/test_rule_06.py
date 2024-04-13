import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_06 import Rule06
class TestRule06(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'tls_enabled': False}); self.assertIsNotNone(Rule06().evaluate(asset))
