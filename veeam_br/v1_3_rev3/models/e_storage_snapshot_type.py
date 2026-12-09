from enum import StrEnum


class EStorageSnapshotType(StrEnum):
    ARCHIVED = "Archived"
    REGULAR = "Regular"
    UNARCHIVED = "Unarchived"

    def __str__(self) -> str:
        return str(self.value)
