from enum import StrEnum


class EUnstructuredDataInventoryBrowseItemType(StrEnum):
    DRIVE = "Drive"
    FILE = "File"
    FOLDER = "Folder"

    def __str__(self) -> str:
        return str(self.value)
