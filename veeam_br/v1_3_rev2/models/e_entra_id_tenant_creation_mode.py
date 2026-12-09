from enum import StrEnum


class EEntraIDTenantCreationMode(StrEnum):
    EXISTINGACCOUNT = "ExistingAccount"
    NEWACCOUNT = "NewAccount"

    def __str__(self) -> str:
        return str(self.value)
