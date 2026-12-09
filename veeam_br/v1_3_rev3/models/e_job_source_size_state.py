from enum import StrEnum


class EJobSourceSizeState(StrEnum):
    CALCULATED = "Calculated"
    CALCULATING = "Calculating"
    FAILED = "Failed"
    PENDING = "Pending"

    def __str__(self) -> str:
        return str(self.value)
