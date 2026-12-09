from enum import Enum


class EExternalRepositoryFolderEncryptionType(str, Enum):
    DISABLED = "Disabled"
    KEYVAULT = "KeyVault"
    KMS = "Kms"
    PASSWORD = "Password"

    def __str__(self) -> str:
        return str(self.value)
