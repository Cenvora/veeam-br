from enum import StrEnum


class EAclObjectKind(StrEnum):
    BACKUP = "backup"
    BACKUPJOB = "backupJob"

    def __str__(self) -> str:
        return str(self.value)
