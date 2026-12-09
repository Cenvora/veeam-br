from enum import StrEnum


class ESQLLogsProcessing(StrEnum):
    BACKUP = "Backup"
    NEVERTRUNCATE = "NeverTruncate"
    TRUNCATE = "Truncate"

    def __str__(self) -> str:
        return str(self.value)
