from enum import StrEnum


class EBackupItemVersionRetentionType(StrEnum):
    ARCHIVE = "Archive"
    BACKUPANDARCHIVE = "BackupAndArchive"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
