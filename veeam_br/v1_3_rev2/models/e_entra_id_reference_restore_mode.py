from enum import StrEnum


class EEntraIdReferenceRestoreMode(StrEnum):
    MERGE = "Merge"
    OVERWRITE = "Overwrite"

    def __str__(self) -> str:
        return str(self.value)
