from apishield_nexus.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "APISHIELD_NEXUS-012"
    title = 'Review Jwt alg none control'
    severity = 'critical'
    field = 'jwt_alg_none'
    operator = 'truthy'
    expected = 'JWT configuration accepts an unsafe algorithm indicator'
    description = 'Detects risky value for jwt_alg_none'
    remediation = 'Allowlist approved signing algorithms and validate issuer and audience.'
