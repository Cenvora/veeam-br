from enum import StrEnum


class EACLHandlingBackupMode(StrEnum):
    FILESANDFOLDERS = "FilesAndFolders"
    FOLDERSONLY = "FoldersOnly"

    def __str__(self) -> str:
        return str(self.value)
