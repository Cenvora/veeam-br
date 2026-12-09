from enum import StrEnum


class EEntraIdTenantDeviceConfigurationSortingProperty(StrEnum):
    DESCRIPTION = "Description"
    DISPLAYNAME = "DisplayName"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"
    TYPE = "Type"
    VERSION = "Version"

    def __str__(self) -> str:
        return str(self.value)
