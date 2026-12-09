from enum import StrEnum


class ECdpRpoPeriodType(StrEnum):
    MINUTES = "Minutes"
    SECONDS = "Seconds"

    def __str__(self) -> str:
        return str(self.value)
