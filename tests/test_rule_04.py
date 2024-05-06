import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_04 import Rule04
class TestRule04(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'schema_validation': False}); self.assertIsNotNone(Rule04().evaluate(asset))
