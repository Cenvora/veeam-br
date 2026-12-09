from enum import StrEnum


class EEntraIdTenantAdminUnitSortingProperty(StrEnum):
    DESCRIPTION = "description"
    DISPLAYNAME = "displayName"
    LASTRESTOREPOINT = "lastRestorePoint"
    OBJECTID = "objectId"
    VISIBILITY = "visibility"

    def __str__(self) -> str:
        return str(self.value)
