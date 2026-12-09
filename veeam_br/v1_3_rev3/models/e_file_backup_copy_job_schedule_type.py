from enum import StrEnum


class EFileBackupCopyJobScheduleType(StrEnum):
    CONTINUOUS = "Continuous"
    CUSTOM = "Custom"

    def __str__(self) -> str:
        return str(self.value)
