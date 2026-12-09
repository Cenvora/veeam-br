from enum import StrEnum


class BottleneckSeverity(StrEnum):
    HARD = "Hard"
    NONE = "None"
    SOFT = "Soft"

    def __str__(self) -> str:
        return str(self.value)
