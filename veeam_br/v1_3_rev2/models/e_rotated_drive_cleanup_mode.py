from enum import StrEnum


class ERotatedDriveCleanupMode(StrEnum):
    CLEARBACKUPFOLDER = "ClearBackupFolder"
    CLEARREPOSITORYFOLDER = "ClearRepositoryFolder"
    DISABLED = "Disabled"

    def __str__(self) -> str:
        return str(self.value)
