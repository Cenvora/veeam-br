from enum import StrEnum


class EFailbackModeType(StrEnum):
    AUTO = "Auto"
    MANUAL = "Manual"
    SCHEDULED = "Scheduled"

    def __str__(self) -> str:
        return str(self.value)
