from enum import StrEnum


class EEntraIdTenantDeviceSortingProperty(StrEnum):
    ACCOUNTENABLED = "AccountEnabled"
    DEVICEVERSION = "DeviceVersion"
    DISPLAYNAME = "DisplayName"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"
    OPERATINGSYSTEM = "OperatingSystem"
    OPERATINGSYSTEMVERSION = "OperatingSystemVersion"

    def __str__(self) -> str:
        return str(self.value)
