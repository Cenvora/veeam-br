from enum import StrEnum


class EDccEventType(StrEnum):
    CLOUDCONNECTION = "CloudConnection"

    def __str__(self) -> str:
        return str(self.value)
