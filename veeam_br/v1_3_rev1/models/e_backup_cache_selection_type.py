from enum import StrEnum


class EBackupCacheSelectionType(StrEnum):
    AUTOMATIC = "Automatic"
    MANUAL = "Manual"

    def __str__(self) -> str:
        return str(self.value)
