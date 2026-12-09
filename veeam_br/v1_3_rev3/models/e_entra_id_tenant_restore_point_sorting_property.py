from enum import StrEnum


class EEntraIdTenantRestorePointSortingProperty(StrEnum):
    CREATIONTIME = "CreationTime"

    def __str__(self) -> str:
        return str(self.value)
