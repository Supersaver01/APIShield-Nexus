import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'cors_wildcard': True}); self.assertIsNotNone(Rule03().evaluate(asset))
