from enum import Enum


class EAzureStorageEntraIdAuthenticationType(str, Enum):
    CERTIFICATE = "Certificate"
    SECRET = "Secret"

    def __str__(self) -> str:
        return str(self.value)
