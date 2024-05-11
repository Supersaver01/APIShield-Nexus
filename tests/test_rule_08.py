import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_08 import Rule08
class TestRule08(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'pagination_limit': 1001}); self.assertIsNotNone(Rule08().evaluate(asset))
