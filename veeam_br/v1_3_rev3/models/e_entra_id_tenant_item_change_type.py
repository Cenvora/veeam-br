from enum import StrEnum


class EEntraIDTenantItemChangeType(StrEnum):
    ADDED = "Added"
    DELETED = "Deleted"

    def __str__(self) -> str:
        return str(self.value)
