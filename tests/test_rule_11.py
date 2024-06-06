import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'audit_logging': False}); self.assertIsNotNone(Rule11().evaluate(asset))
