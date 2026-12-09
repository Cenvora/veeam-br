from enum import Enum


class EStorageSnapshotType(str, Enum):
    ARCHIVED = "Archived"
    REGULAR = "Regular"
    UNARCHIVED = "Unarchived"

    def __str__(self) -> str:
        return str(self.value)
