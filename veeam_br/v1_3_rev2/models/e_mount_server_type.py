from enum import StrEnum


class EMountServerType(StrEnum):
    LINUX = "Linux"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
