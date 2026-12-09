from enum import StrEnum


class EBackupScopeItemType(StrEnum):
    BACKUP = "Backup"
    SNAPSHOT = "Snapshot"

    def __str__(self) -> str:
        return str(self.value)
