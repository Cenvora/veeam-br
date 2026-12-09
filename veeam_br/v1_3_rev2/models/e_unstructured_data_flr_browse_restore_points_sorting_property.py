from enum import StrEnum


class EUnstructuredDataFlrBrowseRestorePointsSortingProperty(StrEnum):
    CREATIONTIME = "CreationTime"

    def __str__(self) -> str:
        return str(self.value)
