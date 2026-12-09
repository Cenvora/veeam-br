from enum import StrEnum


class EEntraIdTenantBitlockerKeySortingProperty(StrEnum):
    DEVICEDISPLAYNAME = "DeviceDisplayName"
    DEVICEID = "DeviceId"
    KEY = "Key"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"

    def __str__(self) -> str:
        return str(self.value)
