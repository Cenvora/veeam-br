from enum import StrEnum


class ESnapshotRetentionType(StrEnum):
    CYCLES = "Cycles"
    DAYS = "Days"

    def __str__(self) -> str:
        return str(self.value)
