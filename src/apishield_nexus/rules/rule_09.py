from apishield_nexus.rules.base import BaseRule


class Rule09(BaseRule):
    rule_id = "APISHIELD_NEXUS-009"
    title = 'Review Idempotency control'
    severity = 'low'
    field = 'idempotency'
    operator = 'falsey'
    expected = 'Sensitive write operation lacks idempotency safeguards'
    description = 'Detects risky value for idempotency'
    remediation = 'Use idempotency keys for retryable financial or state-changing operations.'
