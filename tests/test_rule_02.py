import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'rate_limit': False}); self.assertIsNotNone(Rule02().evaluate(asset))
