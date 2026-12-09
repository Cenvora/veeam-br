from enum import StrEnum


class ECloudBrowserFolderType(StrEnum):
    ARCHIVE = "archive"
    BACKUP = "backup"

    def __str__(self) -> str:
        return str(self.value)
