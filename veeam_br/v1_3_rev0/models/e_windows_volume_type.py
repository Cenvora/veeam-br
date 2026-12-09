from enum import StrEnum


class EWindowsVolumeType(StrEnum):
    CUSTOM = "Custom"
    OS = "OS"

    def __str__(self) -> str:
        return str(self.value)
