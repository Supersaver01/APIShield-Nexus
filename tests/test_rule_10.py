import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_10 import Rule10
class TestRule10(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'versioning': False}); self.assertIsNotNone(Rule10().evaluate(asset))
