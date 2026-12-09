from enum import StrEnum


class EManagedServerState(StrEnum):
    ANY = "Any"
    AVAILABLE = "Available"
    UNAVAILABLE = "Unavailable"

    def __str__(self) -> str:
        return str(self.value)
