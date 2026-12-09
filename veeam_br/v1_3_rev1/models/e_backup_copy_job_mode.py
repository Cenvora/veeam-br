from enum import StrEnum


class EBackupCopyJobMode(StrEnum):
    IMMEDIATE = "Immediate"
    PERIODIC = "Periodic"

    def __str__(self) -> str:
        return str(self.value)
