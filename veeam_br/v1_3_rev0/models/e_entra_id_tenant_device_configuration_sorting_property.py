from enum import StrEnum


class EEntraIdTenantDeviceConfigurationSortingProperty(StrEnum):
    DESCRIPTION = "description"
    DISPLAYNAME = "displayName"
    LASTRESTOREPOINT = "lastRestorePoint"
    OBJECTID = "objectId"
    VERSION = "version"

    def __str__(self) -> str:
        return str(self.value)
