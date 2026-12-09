from enum import StrEnum


class EMountServerSettingsType(StrEnum):
    BOTH = "both"
    LINUX = "linux"
    WINDOWS = "windows"

    def __str__(self) -> str:
        return str(self.value)
