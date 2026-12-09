from enum import Enum


class EStorageHostFiltersOrderColumn(str, Enum):
    NAME = "Name"
    STORAGEPLUGINID = "StoragePluginId"

    def __str__(self) -> str:
        return str(self.value)
