from enum import StrEnum


class ESessionResult(StrEnum):
    FAILED = "Failed"
    NONE = "None"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
