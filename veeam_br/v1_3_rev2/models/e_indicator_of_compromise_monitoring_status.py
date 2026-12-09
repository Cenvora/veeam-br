from enum import StrEnum


class EIndicatorOfCompromiseMonitoringStatus(StrEnum):
    ACTIVE = "Active"
    DISABLED = "Disabled"

    def __str__(self) -> str:
        return str(self.value)
