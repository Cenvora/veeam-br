from enum import StrEnum


class EFlrBrowseMountErrorType(StrEnum):
    FAILED = "Failed"
    SKIPPED = "Skipped"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
