from enum import StrEnum


class EBackupOracleLogsSettings(StrEnum):
    DELETEEXPIREDGBS = "deleteExpiredGBs"
    DELETEEXPIREDHOURS = "deleteExpiredHours"
    PRESERVE = "preserve"

    def __str__(self) -> str:
        return str(self.value)
