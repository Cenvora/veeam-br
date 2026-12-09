from enum import StrEnum


class EPowerOffAction(StrEnum):
    BACKUPATPOWERON = "BackupAtPowerOn"
    SKIPBACKUP = "SkipBackup"

    def __str__(self) -> str:
        return str(self.value)
