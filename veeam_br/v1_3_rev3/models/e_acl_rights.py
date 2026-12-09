from enum import StrEnum


class EAclRights(StrEnum):
    FULL = "full"
    RESTORE = "restore"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
