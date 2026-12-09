from enum import StrEnum


class EStoragePluginFiltersOrderColumn(StrEnum):
    DISPLAYNAME = "DisplayName"
    STORAGETYPENAME = "StorageTypeName"

    def __str__(self) -> str:
        return str(self.value)
