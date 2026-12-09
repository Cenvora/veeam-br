from enum import StrEnum


class EDiskPartitionOperationType(StrEnum):
    REMOVE = "Remove"
    RESIZE = "Resize"
    RESTORE = "Restore"
    UNLOCK = "Unlock"

    def __str__(self) -> str:
        return str(self.value)
