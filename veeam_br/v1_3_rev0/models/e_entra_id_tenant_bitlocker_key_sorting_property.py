from enum import StrEnum


class EEntraIdTenantBitlockerKeySortingProperty(StrEnum):
    DEVICEDISPLAYNAME = "deviceDisplayName"
    DEVICEID = "deviceId"
    KEY = "key"
    LASTRESTOREPOINT = "lastRestorePoint"
    OBJECTID = "objectId"

    def __str__(self) -> str:
        return str(self.value)
