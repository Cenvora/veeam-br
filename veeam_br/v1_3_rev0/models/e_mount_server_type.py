from enum import StrEnum


class EMountServerType(StrEnum):
    LINUX = "linux"
    WINDOWS = "windows"

    def __str__(self) -> str:
        return str(self.value)
