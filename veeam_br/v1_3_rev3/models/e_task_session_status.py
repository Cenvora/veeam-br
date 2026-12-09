from enum import Enum


class ETaskSessionStatus(str, Enum):
    FAILED = "Failed"
    INPROGRESS = "InProgress"
    PENDING = "Pending"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
