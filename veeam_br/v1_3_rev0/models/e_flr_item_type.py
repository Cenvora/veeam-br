from enum import StrEnum


class EFlrItemType(StrEnum):
    DRIVE = "Drive"
    FILE = "File"
    FOLDER = "Folder"
    LINK = "Link"

    def __str__(self) -> str:
        return str(self.value)
