from enum import Enum


class EVeeamDataCloudVaultProviderType(str, Enum):
    AWS = "AWS"
    AZURE = "Azure"

    def __str__(self) -> str:
        return str(self.value)
