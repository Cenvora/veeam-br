from enum import StrEnum


class ETaskSessionType(StrEnum):
    ANTIVIRUS = "Antivirus"
    BACKUP = "Backup"
    REPLICA = "Replica"
    RESTORE = "Restore"

    def __str__(self) -> str:
        return str(self.value)
