from enum import StrEnum


class EEntraIdTenantRoleSortingProperty(StrEnum):
    DESCRIPTION = "Description"
    DISPLAYNAME = "DisplayName"
    ISBUILTIN = "IsBuiltIn"
    ISENABLED = "IsEnabled"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"

    def __str__(self) -> str:
        return str(self.value)
