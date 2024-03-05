from apishield_nexus.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "APISHIELD_NEXUS-004"
    title = 'Review Schema validation control'
    severity = 'high'
    field = 'schema_validation'
    operator = 'falsey'
    expected = 'Request schema validation is disabled'
    description = 'Detects risky value for schema_validation'
    remediation = 'Validate types, lengths, formats and unexpected properties.'
