from enum import StrEnum


class EImmediateScheduleModel(StrEnum):
    BACKUPWINDOW = "BackupWindow"
    CONTINUOUS = "Continuous"

    def __str__(self) -> str:
        return str(self.value)
