from enum import StrEnum


class BottleneckSeverity(StrEnum):
    HARD = "hard"
    NONE = "none"
    SOFT = "soft"

    def __str__(self) -> str:
        return str(self.value)
