from enum import Enum


class EChangeSwitchoverModeType(str, Enum):
    MANUAL = "Manual"
    SCHEDULED = "Scheduled"

    def __str__(self) -> str:
        return str(self.value)
