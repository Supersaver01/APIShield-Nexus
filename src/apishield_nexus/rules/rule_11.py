from apishield_nexus.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "APISHIELD_NEXUS-011"
    title = 'Review Audit logging control'
    severity = 'high'
    field = 'audit_logging'
    operator = 'falsey'
    expected = 'Security-relevant API events are not audited'
    description = 'Detects risky value for audit_logging'
    remediation = 'Log authentication, authorization and administrative events without secrets.'
