from enum import Enum


class EApplicationBackupPolicyRetentionPolicyType(str, Enum):
    DAYS = "Days"

    def __str__(self) -> str:
        return str(self.value)
