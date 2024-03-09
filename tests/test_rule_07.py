import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_07 import Rule07
class TestRule07(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'debug_mode': True}); self.assertIsNotNone(Rule07().evaluate(asset))
