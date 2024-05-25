import unittest
from apishield_nexus.engine.orchestrator import Scanner
from apishield_nexus.reports.html_report import render_html
class TestReports(unittest.TestCase):
    def test_html_output(self): self.assertIn("Security Assessment", render_html(Scanner().scan([])))
