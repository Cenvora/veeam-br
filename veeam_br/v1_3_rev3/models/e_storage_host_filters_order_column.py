from enum import StrEnum


class EStorageHostFiltersOrderColumn(StrEnum):
    NAME = "Name"
    STORAGEPLUGINID = "StoragePluginId"

    def __str__(self) -> str:
        return str(self.value)
