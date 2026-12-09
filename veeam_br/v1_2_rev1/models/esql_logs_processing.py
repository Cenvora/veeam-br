from enum import StrEnum


class ESQLLogsProcessing(StrEnum):
    BACKUP = "backup"
    NEVERTRUNCATE = "neverTruncate"
    PRESERVE = "preserve"
    TRUNCATE = "truncate"

    def __str__(self) -> str:
        return str(self.value)
