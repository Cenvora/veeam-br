from enum import StrEnum


class EVeeamDataCloudVaultProviderType(StrEnum):
    AWS = "AWS"
    AZURE = "Azure"

    def __str__(self) -> str:
        return str(self.value)
