from enum import StrEnum


class ERetainLogBackupsType(StrEnum):
    KEEPONLYDAYS = "KeepOnlyDays"
    UNTILBACKUPDELETED = "untilBackupDeleted"

    def __str__(self) -> str:
        return str(self.value)
