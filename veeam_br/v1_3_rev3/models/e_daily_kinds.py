from enum import StrEnum


class EDailyKinds(StrEnum):
    EVERYDAY = "Everyday"
    SELECTEDDAYS = "SelectedDays"
    WEEKDAYS = "WeekDays"

    def __str__(self) -> str:
        return str(self.value)
