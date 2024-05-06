from apishield_nexus.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "APISHIELD_NEXUS-006"
    title = 'Review Tls enabled control'
    severity = 'critical'
    field = 'tls_enabled'
    operator = 'falsey'
    expected = 'Transport security is not enforced'
    description = 'Detects risky value for tls_enabled'
    remediation = 'Require HTTPS and disable insecure protocol versions.'
