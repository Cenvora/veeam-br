from enum import Enum


class ESnapshotRetentionType(str, Enum):
    CYCLES = "Cycles"
    DAYS = "Days"

    def __str__(self) -> str:
        return str(self.value)
