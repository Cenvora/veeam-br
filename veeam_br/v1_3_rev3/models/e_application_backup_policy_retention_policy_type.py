from enum import StrEnum


class EApplicationBackupPolicyRetentionPolicyType(StrEnum):
    DAYS = "Days"

    def __str__(self) -> str:
        return str(self.value)
