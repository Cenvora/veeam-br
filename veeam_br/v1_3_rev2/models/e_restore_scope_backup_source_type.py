from enum import StrEnum


class ERestoreScopeBackupSourceType(StrEnum):
    BACKUP = "Backup"
    COMPUTER = "Computer"
    JOB = "Job"

    def __str__(self) -> str:
        return str(self.value)
