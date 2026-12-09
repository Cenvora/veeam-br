from enum import StrEnum


class EEntraIDAuditLogRetentionPolicyType(StrEnum):
    DAYS = "Days"
    MONTHS = "Months"
    YEARS = "Years"

    def __str__(self) -> str:
        return str(self.value)
