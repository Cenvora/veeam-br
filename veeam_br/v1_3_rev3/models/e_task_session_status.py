from enum import StrEnum


class ETaskSessionStatus(StrEnum):
    FAILED = "Failed"
    INPROGRESS = "InProgress"
    PENDING = "Pending"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
