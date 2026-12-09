from enum import StrEnum


class ECdpSQLLogsProcessing(StrEnum):
    NEVERTRUNCATE = "NeverTruncate"
    TRUNCATE = "Truncate"

    def __str__(self) -> str:
        return str(self.value)
