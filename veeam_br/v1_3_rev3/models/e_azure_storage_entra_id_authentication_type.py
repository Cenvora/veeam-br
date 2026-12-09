from enum import StrEnum


class EAzureStorageEntraIdAuthenticationType(StrEnum):
    CERTIFICATE = "Certificate"
    SECRET = "Secret"

    def __str__(self) -> str:
        return str(self.value)
