from enum import StrEnum


class ETransactionLogsSettings(StrEnum):
    COPYONLY = "copyOnly"
    PROCESS = "process"

    def __str__(self) -> str:
        return str(self.value)
