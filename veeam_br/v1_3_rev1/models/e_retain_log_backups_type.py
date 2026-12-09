from enum import StrEnum


class ERetainLogBackupsType(StrEnum):
    KEEPONLYDAYS = "KeepOnlyDays"
    UNTILBACKUPDELETED = "UntilBackupDeleted"

    def __str__(self) -> str:
        return str(self.value)
