from enum import StrEnum


class EFileServerHostType(StrEnum):
    BACKUPSERVER = "BackupServer"
    LINUX = "Linux"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
