from enum import StrEnum


class EFileBackupRetentionPolicyType(StrEnum):
    DAYS = "Days"
    MONTHS = "Months"

    def __str__(self) -> str:
        return str(self.value)
