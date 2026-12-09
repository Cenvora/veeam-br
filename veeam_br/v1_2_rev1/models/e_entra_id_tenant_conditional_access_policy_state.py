from enum import StrEnum


class EEntraIdTenantConditionalAccessPolicyState(StrEnum):
    DISABLED = "Disabled"
    ENABLED = "Enabled"
    ENABLEDFORREPORTINGBUTNOTENFORCED = "EnabledForReportingButNotEnforced"

    def __str__(self) -> str:
        return str(self.value)
