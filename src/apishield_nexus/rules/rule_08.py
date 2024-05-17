from apishield_nexus.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "APISHIELD_NEXUS-008"
    title = 'Review Pagination limit control'
    severity = 'medium'
    field = 'pagination_limit'
    operator = 'gt'
    expected = 1000
    description = 'Detects risky value for pagination_limit'
    remediation = 'Enforce bounded pagination and maximum response sizes.'
