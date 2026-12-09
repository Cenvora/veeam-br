from enum import StrEnum


class EProtectionGroupCloudAccountType(StrEnum):
    AWS = "AWS"
    AZURE = "Azure"

    def __str__(self) -> str:
        return str(self.value)
