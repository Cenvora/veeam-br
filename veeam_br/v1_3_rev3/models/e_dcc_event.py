from enum import StrEnum


class EDccEvent(StrEnum):
    CONNECTIONLOST = "ConnectionLost"
    CONNECTIONRESTORED = "ConnectionRestored"

    def __str__(self) -> str:
        return str(self.value)
