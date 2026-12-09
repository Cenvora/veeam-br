from enum import Enum


class EStoragePluginFiltersOrderColumn(str, Enum):
    DISPLAYNAME = "DisplayName"
    STORAGETYPENAME = "StorageTypeName"

    def __str__(self) -> str:
        return str(self.value)
