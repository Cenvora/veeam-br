from enum import Enum


class EActiveDirectorySlaMode(str, Enum):
    ACTIVE = "Active"
    PASSIVE = "Passive"

    def __str__(self) -> str:
        return str(self.value)
