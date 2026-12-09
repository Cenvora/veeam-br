from enum import Enum


class ECdpSQLLogsProcessing(str, Enum):
    NEVERTRUNCATE = "NeverTruncate"
    TRUNCATE = "Truncate"

    def __str__(self) -> str:
        return str(self.value)
