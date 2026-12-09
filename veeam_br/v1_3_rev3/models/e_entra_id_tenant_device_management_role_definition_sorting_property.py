from enum import Enum


class EEntraIdTenantDeviceManagementRoleDefinitionSortingProperty(str, Enum):
    DESCRIPTION = "Description"
    DISPLAYNAME = "DisplayName"
    ISBUILTIN = "IsBuiltIn"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"

    def __str__(self) -> str:
        return str(self.value)
