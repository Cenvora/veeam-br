from enum import StrEnum


class ECdpRetentionPeriodType(StrEnum):
    HOURS = "Hours"
    MINUTES = "Minutes"

    def __str__(self) -> str:
        return str(self.value)
