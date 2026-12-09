from enum import StrEnum


class EInventoryPermissionScope(StrEnum):
    ANY = "Any"
    BACKUP = "Backup"
    RESTORE = "Restore"

    def __str__(self) -> str:
        return str(self.value)
