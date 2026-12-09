from enum import StrEnum


class EProtectedComputerType(StrEnum):
    LINUX = "Linux"

    def __str__(self) -> str:
        return str(self.value)
