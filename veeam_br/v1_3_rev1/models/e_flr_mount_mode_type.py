from enum import StrEnum


class EFlrMountModeType(StrEnum):
    AUTOMATIC = "Automatic"
    MANUAL = "Manual"

    def __str__(self) -> str:
        return str(self.value)
