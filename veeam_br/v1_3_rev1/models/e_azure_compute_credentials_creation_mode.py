from enum import StrEnum


class EAzureComputeCredentialsCreationMode(StrEnum):
    EXISTINGACCOUNT = "ExistingAccount"
    NEWACCOUNT = "NewAccount"

    def __str__(self) -> str:
        return str(self.value)
