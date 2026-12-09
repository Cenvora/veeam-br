from enum import StrEnum


class EFileBackupFLRCopyToRestoreMode(StrEnum):
    CUSTOM = "Custom"
    LATESTPOINT = "LatestPoint"

    def __str__(self) -> str:
        return str(self.value)
