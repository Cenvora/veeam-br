from enum import StrEnum


class EKeyManagementServerType(StrEnum):
    KMS = "KMS"

    def __str__(self) -> str:
        return str(self.value)
