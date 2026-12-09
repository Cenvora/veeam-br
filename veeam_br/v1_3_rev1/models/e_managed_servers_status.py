from enum import StrEnum


class EManagedServersStatus(StrEnum):
    AVAILABLE = "Available"
    UNAVAILABLE = "Unavailable"

    def __str__(self) -> str:
        return str(self.value)
