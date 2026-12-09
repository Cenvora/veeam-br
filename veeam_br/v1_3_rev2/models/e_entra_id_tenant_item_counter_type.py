from enum import StrEnum


class EEntraIDTenantItemCounterType(StrEnum):
    FAILED = "Failed"
    SUCCESSFUL = "Successful"

    def __str__(self) -> str:
        return str(self.value)
