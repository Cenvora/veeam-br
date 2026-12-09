from enum import StrEnum


class EACLHandlingBackupMode(StrEnum):
    FILESANDFOLDERS = "filesAndFolders"
    FOLDERSONLY = "foldersOnly"

    def __str__(self) -> str:
        return str(self.value)
