from enum import StrEnum


class EFileBackupMaskType(StrEnum):
    LEGACY = "Legacy"
    PATH = "Path"
    WILDCARD = "Wildcard"

    def __str__(self) -> str:
        return str(self.value)
