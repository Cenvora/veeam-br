from enum import Enum


class ECdpRetentionPeriodType(str, Enum):
    HOURS = "Hours"
    MINUTES = "Minutes"

    def __str__(self) -> str:
        return str(self.value)
