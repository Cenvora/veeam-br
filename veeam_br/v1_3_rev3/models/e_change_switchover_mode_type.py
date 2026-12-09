from enum import StrEnum


class EChangeSwitchoverModeType(StrEnum):
    MANUAL = "Manual"
    SCHEDULED = "Scheduled"

    def __str__(self) -> str:
        return str(self.value)
