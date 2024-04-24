import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_09 import Rule09
class TestRule09(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'idempotency': False}); self.assertIsNotNone(Rule09().evaluate(asset))
