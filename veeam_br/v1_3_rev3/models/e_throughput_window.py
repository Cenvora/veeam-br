from enum import StrEnum


class EThroughputWindow(StrEnum):
    ENTIRESESSION = "EntireSession"
    LAST5MINUTES = "Last5Minutes"

    def __str__(self) -> str:
        return str(self.value)
