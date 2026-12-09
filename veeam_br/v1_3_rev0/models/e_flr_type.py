from enum import StrEnum


class EFlrType(StrEnum):
    LINUX = "Linux"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
