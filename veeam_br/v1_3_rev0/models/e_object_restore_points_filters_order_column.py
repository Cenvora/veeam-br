from enum import StrEnum


class EObjectRestorePointsFiltersOrderColumn(StrEnum):
    BACKUPID = "BackupId"
    CREATIONTIME = "CreationTime"
    PLATFORMID = "PlatformId"

    def __str__(self) -> str:
        return str(self.value)
