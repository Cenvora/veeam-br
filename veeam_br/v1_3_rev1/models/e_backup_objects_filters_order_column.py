from enum import StrEnum


class EBackupObjectsFiltersOrderColumn(StrEnum):
    NAME = "Name"
    OBJECTID = "ObjectId"
    PLATFORMID = "PlatformId"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
