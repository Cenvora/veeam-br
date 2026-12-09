from enum import StrEnum


class EBackupOracleLogsSettings(StrEnum):
    DELETEEXPIREDGBS = "DeleteExpiredGBs"
    DELETEEXPIREDHOURS = "DeleteExpiredHours"
    PRESERVE = "Preserve"

    def __str__(self) -> str:
        return str(self.value)
