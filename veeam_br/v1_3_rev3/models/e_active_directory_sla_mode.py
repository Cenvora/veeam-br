from enum import StrEnum


class EActiveDirectorySlaMode(StrEnum):
    ACTIVE = "Active"
    PASSIVE = "Passive"

    def __str__(self) -> str:
        return str(self.value)
