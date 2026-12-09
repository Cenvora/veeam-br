from enum import Enum


class EVeeamZipRetentionPeriodType(str, Enum):
    DAYS = "Days"
    MONTHS = "Months"
    YEARS = "Years"

    def __str__(self) -> str:
        return str(self.value)
