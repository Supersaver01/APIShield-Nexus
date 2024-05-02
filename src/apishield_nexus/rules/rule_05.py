from apishield_nexus.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "APISHIELD_NEXUS-005"
    title = 'Review Sensitive data exposed control'
    severity = 'critical'
    field = 'sensitive_data_exposed'
    operator = 'truthy'
    expected = 'Endpoint response may expose sensitive data'
    description = 'Detects risky value for sensitive_data_exposed'
    remediation = 'Minimize response fields and enforce object-level authorization.'
