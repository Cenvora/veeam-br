from enum import StrEnum


class EPeriodicallyKinds(StrEnum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"
    SECONDS = "Seconds"

    def __str__(self) -> str:
        return str(self.value)
