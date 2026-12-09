from enum import StrEnum


class ECloudBrowserFolderType(StrEnum):
    ARCHIVE = "Archive"
    BACKUP = "Backup"

    def __str__(self) -> str:
        return str(self.value)
