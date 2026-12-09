from enum import StrEnum


class EBackupCopyRestorePoints(StrEnum):
    ALL = "All"
    LATEST = "Latest"

    def __str__(self) -> str:
        return str(self.value)
