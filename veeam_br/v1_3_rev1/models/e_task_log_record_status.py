from enum import StrEnum


class ETaskLogRecordStatus(StrEnum):
    FAILED = "Failed"
    NONE = "None"
    SUCCEEDED = "Succeeded"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
