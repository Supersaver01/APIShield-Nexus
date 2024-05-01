from apishield_nexus.engine.orchestrator import Scanner
from apishield_nexus.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))
