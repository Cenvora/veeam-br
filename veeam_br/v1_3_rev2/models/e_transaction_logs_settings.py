from enum import StrEnum


class ETransactionLogsSettings(StrEnum):
    COPYONLY = "CopyOnly"
    PROCESS = "Process"

    def __str__(self) -> str:
        return str(self.value)
