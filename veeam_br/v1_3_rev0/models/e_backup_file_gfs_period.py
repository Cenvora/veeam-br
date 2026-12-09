from enum import StrEnum


class EBackupFileGFSPeriod(StrEnum):
    MONTHLY = "Monthly"
    NONE = "None"
    QUARTERLY = "Quarterly"
    WEEKLY = "Weekly"
    YEARLY = "Yearly"

    def __str__(self) -> str:
        return str(self.value)
