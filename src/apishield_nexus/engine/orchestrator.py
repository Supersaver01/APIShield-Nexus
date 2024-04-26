from apishield_nexus.models.asset import Asset
from apishield_nexus.models.scan import ScanResult
from apishield_nexus.engine.evaluator import Evaluator
from apishield_nexus.engine.normalizer import normalize_inventory
from apishield_nexus.engine.dedupe import deduplicate

class Scanner:
    def __init__(self, evaluator=None): self.evaluator = evaluator or Evaluator()
    def scan(self, raw_assets):
        normalized = normalize_inventory(raw_assets)
        assets = [Asset.from_dict(item) for item in normalized]
        findings = []
        for asset in assets: findings.extend(self.evaluator.evaluate(asset))
        return ScanResult(scanned_assets=len(assets), findings=deduplicate(findings))
