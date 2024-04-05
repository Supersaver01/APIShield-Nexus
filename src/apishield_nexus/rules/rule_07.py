from apishield_nexus.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "APISHIELD_NEXUS-007"
    title = 'Review Debug mode control'
    severity = 'high'
    field = 'debug_mode'
    operator = 'truthy'
    expected = 'Debug mode is enabled in a deployed API'
    description = 'Detects risky value for debug_mode'
    remediation = 'Disable debug responses and protect internal diagnostics.'
