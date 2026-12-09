from enum import StrEnum


class EScriptPeriodicityType(StrEnum):
    BACKUPSESSIONS = "BackupSessions"
    DAYS = "Days"

    def __str__(self) -> str:
        return str(self.value)
