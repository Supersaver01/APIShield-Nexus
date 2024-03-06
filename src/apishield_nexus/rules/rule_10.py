from apishield_nexus.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "APISHIELD_NEXUS-010"
    title = 'Review Versioning control'
    severity = 'low'
    field = 'versioning'
    operator = 'falsey'
    expected = 'API versioning or lifecycle policy is absent'
    description = 'Detects risky value for versioning'
    remediation = 'Define versioning, deprecation and compatibility policy.'
