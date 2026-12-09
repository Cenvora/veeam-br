from enum import Enum


class EThroughputWindow(str, Enum):
    ENTIRESESSION = "EntireSession"
    LAST5MINUTES = "Last5Minutes"

    def __str__(self) -> str:
        return str(self.value)
