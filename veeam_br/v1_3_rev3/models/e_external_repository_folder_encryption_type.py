from enum import StrEnum


class EExternalRepositoryFolderEncryptionType(StrEnum):
    DISABLED = "Disabled"
    KEYVAULT = "KeyVault"
    KMS = "Kms"
    PASSWORD = "Password"

    def __str__(self) -> str:
        return str(self.value)
