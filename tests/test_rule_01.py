import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_01 import Rule01
class TestRule01(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'auth_required': False}); self.assertIsNotNone(Rule01().evaluate(asset))
