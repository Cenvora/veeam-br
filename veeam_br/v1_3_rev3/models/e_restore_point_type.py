from enum import StrEnum


class ERestorePointType(StrEnum):
    CDP = "Cdp"
    DIFFERENT = "Different"
    FULL = "Full"
    INCREMENT = "Increment"
    ROLLBACK = "Rollback"
    SNAPSHOT = "Snapshot"

    def __str__(self) -> str:
        return str(self.value)
