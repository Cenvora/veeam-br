from enum import StrEnum


class EAccountPermissionType(StrEnum):
    ALLOWEVERYONE = "AllowEveryone"
    ALLOWSELECTED = "AllowSelected"
    DENYEVERYONE = "DenyEveryone"

    def __str__(self) -> str:
        return str(self.value)
