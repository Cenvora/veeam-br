from enum import StrEnum


class EScaleOutRepositoryExtentType(StrEnum):
    ARCHIVE = "Archive"
    CAPACITY = "Capacity"
    PERFORMANCE = "Performance"

    def __str__(self) -> str:
        return str(self.value)
