from enum import Enum


class EJobSourceSizeState(str, Enum):
    CALCULATED = "Calculated"
    CALCULATING = "Calculating"
    FAILED = "Failed"
    PENDING = "Pending"

    def __str__(self) -> str:
        return str(self.value)
