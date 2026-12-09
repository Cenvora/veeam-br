from enum import StrEnum


class EEntraIdTenantDeviceManagementRoleDefinitionSortingProperty(StrEnum):
    DESCRIPTION = "Description"
    DISPLAYNAME = "DisplayName"
    ISBUILTIN = "IsBuiltIn"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"

    def __str__(self) -> str:
        return str(self.value)
