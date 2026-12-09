from enum import Enum


class EDccEventType(str, Enum):
    CLOUDCONNECTION = "CloudConnection"

    def __str__(self) -> str:
        return str(self.value)
