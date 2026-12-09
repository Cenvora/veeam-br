from enum import Enum


class ECdpRpoPeriodType(str, Enum):
    MINUTES = "Minutes"
    SECONDS = "Seconds"

    def __str__(self) -> str:
        return str(self.value)
