import unittest
from apishield_nexus.models.asset import Asset
from apishield_nexus.rules.rule_12 import Rule12
class TestRule12(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'jwt_alg_none': True}); self.assertIsNotNone(Rule12().evaluate(asset))
