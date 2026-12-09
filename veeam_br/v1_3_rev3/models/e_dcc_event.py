from enum import Enum


class EDccEvent(str, Enum):
    CONNECTIONLOST = "ConnectionLost"
    CONNECTIONRESTORED = "ConnectionRestored"

    def __str__(self) -> str:
        return str(self.value)
