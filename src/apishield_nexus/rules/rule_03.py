from apishield_nexus.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "APISHIELD_NEXUS-003"
    title = 'Review Cors wildcard control'
    severity = 'medium'
    field = 'cors_wildcard'
    operator = 'truthy'
    expected = 'Wildcard CORS policy is enabled'
    description = 'Detects risky value for cors_wildcard'
    remediation = 'Allow only trusted origins and avoid credentialed wildcard access.'
