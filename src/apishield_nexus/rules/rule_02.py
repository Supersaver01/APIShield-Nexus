from apishield_nexus.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "APISHIELD_NEXUS-002"
    title = 'Review Rate limit control'
    severity = 'high'
    field = 'rate_limit'
    operator = 'falsey'
    expected = 'Rate limiting is not configured'
    description = 'Detects risky value for rate_limit'
    remediation = 'Apply per-identity and per-IP rate limits with abuse monitoring.'
