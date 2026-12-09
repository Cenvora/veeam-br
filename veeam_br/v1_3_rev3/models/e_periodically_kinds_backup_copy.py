from enum import StrEnum


class EPeriodicallyKindsBackupCopy(StrEnum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"

    def __str__(self) -> str:
        return str(self.value)
