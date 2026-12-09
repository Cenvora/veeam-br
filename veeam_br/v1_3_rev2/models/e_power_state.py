from enum import StrEnum


class EPowerState(StrEnum):
    POWEREDOFF = "PoweredOff"
    POWEREDON = "PoweredOn"
    SUSPENDED = "Suspended"

    def __str__(self) -> str:
        return str(self.value)
