from enum import StrEnum


class EObjectStorageBackupMaskType(StrEnum):
    FULLPATH = "FullPath"
    LEGACY = "Legacy"
    RELATIVEPATH = "RelativePath"

    def __str__(self) -> str:
        return str(self.value)
