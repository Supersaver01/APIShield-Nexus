from apishield_nexus.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "APISHIELD_NEXUS-001"
    title = 'Review Auth required control'
    severity = 'critical'
    field = 'auth_required'
    operator = 'falsey'
    expected = 'Endpoint does not require authentication'
    description = 'Detects risky value for auth_required'
    remediation = 'Require authentication for non-public operations and document public exceptions.'
