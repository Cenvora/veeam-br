from enum import StrEnum


class ETaskSessionType(StrEnum):
    ANTIVIRUS = "Antivirus"
    BACKUP = "Backup"
    CDP = "Cdp"
    MOVECOPY = "MoveCopy"
    REPLICA = "Replica"
    RESTORE = "Restore"

    def __str__(self) -> str:
        return str(self.value)
