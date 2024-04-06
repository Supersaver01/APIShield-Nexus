import unittest
from apishield_nexus.engine.orchestrator import Scanner
class TestEndToEnd(unittest.TestCase):
    def test_sample_rule_detects(self):
        data=[{"id":"x","type":"demo","name":"demo","attributes":{'auth_required': False}}]
        self.assertGreaterEqual(len(Scanner().scan(data).findings),1)
