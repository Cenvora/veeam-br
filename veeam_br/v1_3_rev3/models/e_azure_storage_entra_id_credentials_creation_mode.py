from enum import Enum


class EAzureStorageEntraIdCredentialsCreationMode(str, Enum):
    EXISTINGACCOUNT = "ExistingAccount"
    NEWACCOUNT = "NewAccount"

    def __str__(self) -> str:
        return str(self.value)
