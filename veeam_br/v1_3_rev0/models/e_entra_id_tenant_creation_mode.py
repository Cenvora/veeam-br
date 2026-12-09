from enum import StrEnum


class EEntraIDTenantCreationMode(StrEnum):
    EXISTINGACCOUNT = "existingAccount"
    NEWACCOUNT = "newAccount"

    def __str__(self) -> str:
        return str(self.value)
