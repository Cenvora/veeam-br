from enum import StrEnum


class EMountServerSettingsType(StrEnum):
    BOTH = "Both"
    LINUX = "Linux"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
