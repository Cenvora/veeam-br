from enum import StrEnum


class EEmailNotificationSchedule(StrEnum):
    DAILY = "Daily"
    IMMEDIATE = "Immediate"

    def __str__(self) -> str:
        return str(self.value)
